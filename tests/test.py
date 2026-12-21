import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "plugins/show-me/skills/show-me/scripts"


class Proof(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "project"
        subprocess.run(["sh", HERE / "scene.sh", self.root], check=True)

    def compare(self, data=None):
        path = self.root / "orders/runs.csv"
        if data:
            path.write_text(data)
        return subprocess.run([sys.executable, SCRIPTS / "chart.py", "compare", path, "ms"],
                              capture_output=True, text=True)

    def test_timings(self):
        result = self.compare()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("| Median | 110 | 85 | -25 | -22.7% |", result.stdout)
        self.assertIn("n=3", result.stdout)

    def test_zero_and_unequal_samples(self):
        result = self.compare("build,ms\nnew,1\nold,0\nnew,4\n")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("| Median | 0 | 2.5 | +2.5 | — |", result.stdout)
        self.assertIn("n=1", result.stdout)
        self.assertIn("n=2", result.stdout)

    def test_no_fabricated_comparison(self):
        for rows in ("old,1", "old,1\nnew,nan", "old,1\nnew,", "other,1\nold,2\nnew,3"):
            with self.subTest(rows=rows):
                result = self.compare("build,ms\n" + rows + "\n")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("error:", result.stderr)

    def test_capture(self):
        folder = self.root / "profile"
        def drive(before, after, name):
            return subprocess.run(["node", SCRIPTS / "capture.cjs", before, after,
                                   name, "Save", "Saved"], cwd=folder, capture_output=True, text=True)
        result = drive("before.html", "after.html", "proof")
        self.assertEqual(result.returncode, 0, result.stderr)
        files = set(path.name for path in (folder / "proof").iterdir())
        self.assertEqual(files, {"before-light.png", "after-light.png", "before-dark.png",
                                 "after-dark.png", "action.webm", "index.html"})
        page = (folder / "proof/index.html").read_text()
        for name in files - {"index.html"}:
            self.assertIn('"' + name + '"', page)
        self.assertIn("Saved", page)
        self.assertNotEqual(drive("before.html", "after.html", "proof").returncode, 0)
        failed = drive("after.html", "before.html", "broken")
        self.assertNotEqual(failed.returncode, 0)
        self.assertIn("Saved", failed.stderr)
        self.assertFalse((folder / "broken/action.webm").exists())
        self.assertFalse((folder / "broken/index.html").exists())


if __name__ == "__main__":
    unittest.main()
