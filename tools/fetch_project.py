#!/usr/bin/env python3
"""Télécharger des ressources pédagogiques publiques, sans les exécuter."""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "projects"
MAX_BYTES = 50 * 1024 * 1024
MODULES = {"resources/dymos", "resources/pdm4ar", "resources/racetrajectory"}


def manifests():
    return [json.loads(p.read_text(encoding="utf-8"))
            for p in sorted(PROJECTS.glob("*/sources.json"))]


def local_path(folder: Path, filename: str) -> Path:
    # Manifest paths must be simple names, even on Windows.
    if (not filename or filename in {".", ".."} or "/" in filename
            or "\\" in filename or ":" in filename or Path(filename).name != filename):
        raise ValueError(f"Nom de fichier invalide : {filename}")
    dest = folder / filename
    if dest.resolve().parent != folder.resolve():
        raise ValueError(f"Chemin non autorisé : {dest}")
    return dest


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if hasattr(hashlib, "file_digest") else hashlib.sha256(stream.read()).hexdigest()


def validate(path: Path, item: dict):
    size = path.stat().st_size
    if not 0 < size <= MAX_BYTES:
        raise ValueError("Taille inattendue")
    with path.open("rb") as stream:
        head = stream.read(1024)
    kind = item["kind"]
    if kind == "pdf" and not head.startswith(b"%PDF-"):
        raise ValueError("La réponse n'est pas un PDF")
    if kind == "zip":
        if not zipfile.is_zipfile(path):
            raise ValueError("La réponse n'est pas un ZIP")
        # Validate archive headers only. Never extract or execute files.
        with zipfile.ZipFile(path) as archive:
            if not archive.namelist():
                raise ValueError("Archive vide")
    if kind == "html":
        sample = path.read_text(encoding="utf-8", errors="replace")
        if "<html" not in sample[:8192].lower() and "<!doctype" not in sample[:8192].lower():
            raise ValueError("La réponse n'est pas une page HTML")
        if item.get("marker", "").casefold() not in sample.casefold():
            raise ValueError("Titre attendu absent ; ouvrir la source originale")
    if kind in {"text", "csv"}:
        if b"\x00" in head or b"<html" in head.lower() or b"<!doctype html" in head.lower():
            raise ValueError("La réponse n'est pas un fichier de données ou de code")
        if kind == "csv":
            with path.open(encoding="utf-8") as stream:
                rows = [r for r in csv.reader(stream) if r and not r[0].startswith("#")]
            if not rows or len(rows[0]) < 2:
                raise ValueError("CSV sans données")
    digest = sha256(path)
    if item.get("sha256_pinned") and digest != item["sha256_pinned"]:
        raise ValueError("Empreinte du fichier fixé différente")
    return size, digest


def download(item: dict, folder: Path, refresh: bool = False):
    dest = local_path(folder, item["filename"])
    url = item["url"]
    if urllib.parse.urlparse(url).scheme != "https":
        raise ValueError("Seules les URL HTTPS sont autorisées")
    if dest.exists() and not refresh:
        size, digest = validate(dest, item)
        return {"file": dest.name, "source": url, "status": "existing",
                "size": size, "sha256": digest}
    last_error = None
    for attempt in range(2):
        tmp = None
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "GSR1-GINF1 academic-resource-fetch/1.0"})
            with urllib.request.urlopen(request, timeout=25) as response:
                if urllib.parse.urlparse(response.geturl()).scheme != "https":
                    raise ValueError("Redirection non HTTPS")
                with tempfile.NamedTemporaryFile(dir=folder, prefix=".download-", delete=False) as stream:
                    tmp = Path(stream.name)
                    size = 0
                    while True:
                        chunk = response.read(65536)
                        if not chunk:
                            break
                        size += len(chunk)
                        if size > MAX_BYTES:
                            raise ValueError("Limite de 50 Mio dépassée")
                        stream.write(chunk)
                size, digest = validate(tmp, item)
                final = response.geturl()
            tmp.replace(dest)
            return {"file": dest.name, "source": url, "final_url": final,
                    "status": "downloaded", "size": size, "sha256": digest}
        except (OSError, ValueError, urllib.error.URLError, zipfile.BadZipFile) as exc:
            last_error = exc
            if tmp is not None:
                tmp.unlink(missing_ok=True)
            if isinstance(exc, ValueError) or isinstance(exc, urllib.error.HTTPError) and exc.code not in {429, 500, 502, 503, 504}:
                break
            if attempt == 0:
                time.sleep(2)
    raise RuntimeError(str(last_error))


def init_modules(project: dict):
    modules = project["submodules"]
    if not modules:
        return True
    if not set(modules).issubset(MODULES):
        raise ValueError("Sous-module non autorisé dans le manifeste")
    if not (ROOT / ".git").exists() or not shutil.which("git"):
        print("  Code : clone Git requis. Consultez les liens dans le README du projet.")
        return False
    result = subprocess.run(["git", "-C", str(ROOT), "submodule", "update", "--init", "--", *modules], check=False)
    return result.returncode == 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", nargs="?", help="Numéro (01–13), nom de dossier ou all")
    parser.add_argument("--list", action="store_true", help="Afficher les projets")
    parser.add_argument("--with-code", action="store_true", help="Initialiser uniquement les sous-modules du projet")
    parser.add_argument("--include-optional", action="store_true", help="Télécharger aussi les ressources complémentaires")
    parser.add_argument("--refresh", action="store_true", help="Retélécharger les ressources existantes après validation")
    args = parser.parse_args(argv)
    items = manifests()
    if args.list:
        for p in items:
            print(f"{p['id']}  {p['slug']}  {p['title']}")
        return 0
    if not args.project:
        parser.error("Choisir un projet ou utiliser --list")
    choice = args.project.lower()
    if choice.isdigit():
        choice = choice.zfill(2)
    chosen = [p for p in items if choice in {"all", p["id"], p["slug"]}]
    if not chosen:
        parser.error("Projet inconnu. Utiliser --list.")
    failed = False
    for project in chosen:
        print(f"\n{project['title']}")
        folder = PROJECTS / project["slug"] / "materials"
        folder.mkdir(parents=True, exist_ok=True)
        receipts = []
        for item in project["files"]:
            if item.get("optional") and not args.include_optional:
                print(f"  Facultatif : {item['filename']}")
                continue
            try:
                record = download(item, folder, args.refresh)
                receipts.append(record)
                print(f"  OK {record['file']} ({record['size']} octets)")
            except Exception as exc:
                failed = True
                receipts.append({"file": item["filename"], "source": item["url"],
                                 "status": "failed", "error": str(exc)})
                print(f"  ECHEC {item['filename']}: {exc}\n  Ouvrir : {item['url']}", file=sys.stderr)
        if args.with_code and not init_modules(project):
            failed = True
        stamp = {"project": project["id"], "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
                 "files": receipts, "requested_submodules": project["submodules"] if args.with_code else []}
        (folder / "download-receipt.json").write_text(json.dumps(stamp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"  Dossier : {folder.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
