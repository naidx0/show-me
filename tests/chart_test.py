"""Charts must be right, readable anywhere and unable to flatter the numbers."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
CHART = ROOT / "plugins/show-me/skills/show-me/scripts/chart.py"
SVG = "{http://www.w3.org/2000/svg}"


class Chart(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def run_chart(self, *args, data=None, env=None):
        if data is not None:
            (self.root / "data.csv").write_text(data, encoding="utf-8")
        return subprocess.run([sys.executable, CHART, *map(str, args)], cwd=self.root, env=env,
                              capture_output=True, encoding="utf-8")

    def ok(self, *args, **kwargs):
        result = self.run_chart(*args, **kwargs)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def refused(self, *args, **kwargs):
        result = self.run_chart(*args, **kwargs)
        self.assertEqual(result.returncode, 2, result.stdout)
        self.assertEqual(result.stdout, "")

    def runs(self, old, new):
        return "build,ms\n" + "".join(f"old,{v}\n" for v in old) + "".join(f"new,{v}\n" for v in new)

    def test_compare_draws_every_run(self):
        out = self.ok("compare", "data.csv", "ms", "--better", "lower", "--svg", "out.svg",
                      data=self.runs([200, 210, 190, 205, 195], [100, 110, 90, 105, 95]))
        self.assertIn("| Median | 200 | 100 | -100 better | -50.0% |", out)
        self.assertIn("| Range | 190–210 | 90–110 |", out)
        bars = [line.count("█") for line in out.splitlines() if "█" in line]
        self.assertEqual(bars, [22, 11, 24, 12])
        dots = [float(dot.get("cx")) for dot in ElementTree.parse(self.root / "out.svg").iter(SVG + "circle")]
        self.assertEqual(len(dots), 10)
        self.assertAlmostEqual(dots[0], 90 + 200 / 210 * 440, places=1)

    def test_compare_wont_oversell(self):
        few = self.ok("compare", "data.csv", "ms", "--svg", "few.svg", data=self.runs([9, 9, 9], [1, 1, 1]))
        self.assertIn("so no chart", few)
        self.assertNotIn("█", few)
        self.assertFalse((self.root / "few.svg").exists())
        noisy = self.ok("compare", "data.csv", "ms", data=self.runs([90, 100, 110, 95, 120], [85, 98, 115, 92, 105]))
        self.assertIn("Don't claim a clear change", noisy)
        clear = self.ok("compare", "data.csv", "ms", data=self.runs([200] * 5, [100] * 5))
        self.assertNotIn("Don't claim", clear)
        worse = self.ok("compare", "data.csv", "ms", "--better", "lower", data=self.runs([100] * 5, [200] * 5))
        self.assertIn("+100 **worse**", worse)
        tail = self.ok("compare", "data.csv", "ms", "--better", "lower",
                       data=self.runs([100] * 20, [50] * 18 + [900] * 2))
        self.assertIn("| Median | 100 | 50 | -50 better |", tail)
        self.assertIn("| p95 | 100 | 900 | +800 **worse** |", tail)
        chart = [line.count("█") for line in tail.split("```")[1].splitlines() if "ms" in line]
        self.assertEqual(max(chart), chart[3], "the regression must be the longest bar in the chart")
        scores = self.ok("compare", "data.csv", "ms", "--better", "higher",
                         data=self.runs([50] * 20, [90] * 18 + [1] * 2))
        self.assertIn("| p5 | 50 | 1 | -49 **worse** |", scores)

    def test_bars(self):
        rows = "part,kB\n" + "".join(f"p{i},{i}\n" for i in range(1, 11)) + "tiny,0.01\n"
        out = self.ok("bars", "data.csv", "part", "kB", data=rows)
        self.assertLess(out.index("p10"), out.index("p9 "))
        self.assertIn("3 smaller rows not shown.", out)
        self.assertNotIn("Other", out)
        self.assertIn("Other (3)", self.ok("bars", "data.csv", "part", "kB", "--share"))
        small = self.ok("bars", "data.csv", "part", "kB", data="part,kB\na,5000\nb,20\nc,1\nz,0\n")
        self.assertIn("▏", next(line for line in small.splitlines() if line.startswith("c")))
        self.assertNotRegex(next(line for line in small.splitlines() if line.startswith("z")), "[▏█]")
        self.assertNotIn("█", self.ok("bars", "data.csv", "part", "kB", data="part,kB\na,5\nb,2\n"))
        for rows in ("a,1\nb,-2\nc,3", "a,1\na,2\nc,3", "a,0\nb,0\nc,0", "a,1\nb,\nc,3", "a,1\nb,inf\nc,2"):
            with self.subTest(rows):
                self.refused("bars", "data.csv", "part", "kB", data="part,kB\n" + rows + "\n")

    def test_svg_is_safe_and_never_replaced(self):
        rows = 'part,kB\n"<script>x</script>",3\n"a & ""b""",2\nc,1\n'
        self.ok("bars", "data.csv", "part", "kB", "--svg", "out.svg", "--title", "Size <now>", data=rows)
        first = (self.root / "out.svg").read_bytes()
        texts = [node.text for node in ElementTree.fromstring(first).iter(SVG + "text")]
        self.assertIn("<script>x</script>", texts)
        self.assertIn("Size <now>", texts)
        self.assertNotIn(b"<script", first)
        self.assertEqual(self.run_chart("bars", "data.csv", "part", "kB", "--svg", "out.svg").returncode, 2)
        self.assertEqual((self.root / "out.svg").read_bytes(), first)

    def test_trend_shows_gaps_and_its_scale(self):
        out = self.ok("trend", "data.csv", "day", "ms", "--svg", "out.svg",
                      data="day,ms\na,100\nb,110\nc,\nd,120\ne,90\nf,95\n")
        self.assertIn("a **100** → f **95**", out)
        self.assertIn("·", out.split("```")[1])
        self.assertIn("not from zero. 1 missing", out)
        tree = ElementTree.parse(self.root / "out.svg")
        self.assertEqual(len(list(tree.iter(SVG + "polyline"))), 2)
        self.assertIn("Scale starts at 90, not zero.", (self.root / "out.svg").read_text())
        flat = self.ok("trend", "data.csv", "day", "ms", data="day,ms\n" + "".join(f"{i},7\n" for i in range(6)))
        self.assertIn("▄▄▄▄▄▄", flat)
        self.assertIn("so no chart", self.ok("trend", "data.csv", "day", "ms", data="day,ms\na,1\nb,2\n"))
        self.refused("trend", "data.csv", "day", "ms", data="day,ms\na,\n")

    def test_meter(self):
        for args, expected in (
                (("312", "480", "items"), "`" + "█" * 13 + "░" * 7 + "` 312 / 480 items (65%)"),
                (("479", "480"), "`" + "█" * 19 + "░` 479 / 480 (99.7%)"),
                (("99999", "100000"), "`" + "█" * 19 + "░` 99999 / 100000 (99.9%)"),
                (("1", "500"), "`█" + "░" * 19 + "` 1 / 500 (<1%)"),
                (("0", "5"), "`" + "░" * 20 + "` 0 / 5 (0%)"),
                (("5", "5"), "`" + "█" * 20 + "` 5 / 5 (100%)"),
                (("392", "380", "kB"), "`" + "█" * 20 + "` 392 / 380 kB (103.1%, over by 12 kB)")):
            with self.subTest(args):
                self.assertEqual(self.ok("meter", *args).strip(), expected)
        self.refused("meter", "1", "0")
        self.refused("meter", "nan", "5")

    def test_windows_console_encoding(self):
        self.assertIn("█", self.ok("meter", "1", "2", env=dict(os.environ, PYTHONIOENCODING="cp1252")))

    def test_readme_chart_matches_its_data(self):
        out = self.ok("compare", ROOT / "docs/sample-runs.csv", "ms", "--better", "lower",
                      "--title", "Page load in ms, lower is better", "--svg", "chart.svg")
        self.assertEqual((self.root / "chart.svg").read_text(), (ROOT / "docs/chart.svg").read_text())
        readme = (ROOT / "README.md").read_text()
        for line in out.split("```")[1].splitlines()[1:]:
            self.assertIn(line, readme)


if __name__ == "__main__":
    unittest.main()
