import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import importlib.util

spec = importlib.util.spec_from_file_location("fetch_project", Path(__file__).resolve().parents[1] / "tools/fetch_project.py")
fetch_project = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fetch_project)


class Response(io.BytesIO):
    def geturl(self):
        return "https://example.edu/report.pdf"


class FetchTests(unittest.TestCase):
    def item(self, **kw):
        return {"filename": "report.pdf", "url": "https://example.edu/report.pdf", "kind": "pdf", **kw}

    def test_public_pdf_and_existing(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with patch.object(fetch_project.urllib.request, "urlopen", return_value=Response(b"%PDF-1.5 fake")) as get:
                record = fetch_project.download(self.item(), folder)
                self.assertEqual(record["status"], "downloaded")
                self.assertEqual((folder / "report.pdf").read_bytes(), b"%PDF-1.5 fake")
                self.assertEqual(fetch_project.download(self.item(), folder)["status"], "existing")
                self.assertEqual(get.call_count, 1)

    def test_reject_wrong_type_and_keep_old_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            p = folder / "report.pdf"
            p.write_bytes(b"%PDF-1.5 old")
            with patch.object(fetch_project.urllib.request, "urlopen", return_value=Response(b"<html>login</html>")):
                with self.assertRaises(RuntimeError):
                    fetch_project.download(self.item(), folder, refresh=True)
            self.assertEqual(p.read_bytes(), b"%PDF-1.5 old")
            self.assertEqual(list(folder.iterdir()), [p])

    def test_pinned_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(fetch_project.urllib.request, "urlopen", return_value=Response(b"%PDF-1.5 unexpected")):
                with self.assertRaises(RuntimeError):
                    fetch_project.download(self.item(sha256_pinned="0" * 64), Path(tmp))
            self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_reject_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("../file", "..\\file", "C:\\file", ".", "/file"):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    fetch_project.local_path(Path(tmp), name)

    def test_manifests(self):
        projects = fetch_project.manifests()
        self.assertEqual(len(projects), 13)
        self.assertEqual(sum(p["priority"] for p in projects), 11)
        for p in projects:
            self.assertTrue((fetch_project.PROJECTS / p["slug"] / "README.md").exists())
            self.assertTrue(set(p["submodules"]) <= fetch_project.MODULES)
            for item in p["files"]:
                self.assertTrue(item["url"].startswith("https://"))
                self.assertGreater(item["observed_bytes"], 0)


if __name__ == "__main__":
    unittest.main()
