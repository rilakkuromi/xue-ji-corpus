import unittest, tempfile, os, shutil
from unittest.mock import patch
import queue_worker as w
import engine as e
from pathlib import Path


class Tests(unittest.TestCase):
    def setUp(self):
        self.here = Path.cwd()
        self.t = tempfile.TemporaryDirectory()
        os.chdir(self.t.name)
        self.p = Path("sample.tiff")
        im = e.Image.new("L", (80, 80), 255)
        im.save(self.p, save_all=True, append_images=[im])
        self.j = dict(
            job_id="fixture",
            page_scope="all",
            expected_sha256="",
            task_profile="vertical-v1",
        )

    def tearDown(self):
        os.chdir(self.here)
        self.t.cleanup()

    def test_mismatch(self):
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            e.run(dict(self.j, expected_sha256="0" * 64), self.p)

    def test_model_missing(self):
        with self.assertRaisesRegex(RuntimeError, "partial"):
            e.run(self.j, self.p)
        self.assertEqual(
            len(
                e.json.loads(next(Path("out").rglob("manifest.json")).read_text())[
                    "missing"
                ]
            ),
            2,
        )

    def test_resume(self):
        with patch.object(e, "recognize", side_effect=[("甲", []), ValueError()]):
            with self.assertRaises(RuntimeError):
                e.run(self.j, self.p)
        with patch.object(e, "recognize", return_value=("乙", [])) as f:
            out = e.run(self.j, self.p)
            e.run(self.j, self.p)
            self.assertEqual(f.call_count, 1)
            self.assertEqual((out / "raw.txt").read_text(), "甲\n\f\n乙")
        with patch.object(
            w,
            "gh",
            side_effect=[{"object": {"sha": "a"}}, {"tree": {"sha": "b"}}, w.Retry()],
        ):
            with self.assertRaises(w.Retry):
                w.upload(out)
        with patch.object(
            w,
            "gh",
            side_effect=[
                {"object": {"sha": "a"}},
                {"tree": {"sha": "b"}},
                {"sha": "b"},
                {"encoding": "base64", "content": ""},
            ],
        ):
            with self.assertRaises(ValueError):
                w.upload(out)

    def test_no_network(self):
        with patch.object(
            w.subprocess, "run", side_effect=w.subprocess.TimeoutExpired("gh", 240)
        ):
            with self.assertRaises(w.Retry):
                w.gh("issues")

    def test_private_address(self):
        with self.assertRaises(ValueError):
            w.download("https://127.0.0.1/", Path("local"))


if __name__ == "__main__":
    unittest.main()
