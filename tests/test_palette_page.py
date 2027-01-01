import json
import os
import re
import shutil
import subprocess
import unittest
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "palette.html"


class PalettePageTests(unittest.TestCase):
    """Runs the script of palette.html in Node, where it finds no document and only defines its functions."""

    @classmethod
    def setUpClass(cls):
        cls.node = shutil.which("node")
        if cls.node is None:
            if os.environ.get("CI"):
                raise RuntimeError("Node is needed to test palette.html")
            raise unittest.SkipTest("Node is needed to test palette.html")
        cls.script = re.search(r"<script>(.*)</script>", PAGE.read_text(encoding="utf-8"), re.S).group(1)

    def js(self, expression):
        code = f"{self.script}\nprocess.stdout.write(JSON.stringify({expression}));"
        run = subprocess.run([self.node, "-"], input=code, capture_output=True, encoding="utf-8")
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def palette(self, rule, base):
        return self.js(f"palette({json.dumps(rule)}, parseHex({json.dumps(base)})).map(toHex)")

    def test_analogous(self):
        self.assertEqual(
            self.palette("analogous", "#ff6633"),
            ["#ff33cc", "#ff3366", "#ff6633", "#ffcc33", "#ccff33"],
        )

    def test_monochromatic(self):
        self.assertEqual(
            self.palette("monochromatic", "#ff6633"),
            ["#ffd9cc", "#ffb399", "#ff6633", "#993d1f", "#996b5c"],
        )

    def test_triad(self):
        self.assertEqual(
            self.palette("triad", "#ff6633"),
            ["#33ff66", "#1f993d", "#ff6633", "#3d1f99", "#6633ff"],
        )

    def test_complementary(self):
        self.assertEqual(
            self.palette("complementary", "#ff6633"),
            ["#ffb399", "#993d1f", "#ff6633", "#1f7a99", "#33ccff"],
        )

    def test_shades(self):
        self.assertEqual(
            self.palette("shades", "#ff6633"),
            ["#993d1f", "#cc5229", "#ff6633", "#33140a", "#662914"],
        )

    def test_shades_continue_at_the_other_end(self):
        self.assertEqual(self.palette("shades", "#000000"), ["#999999", "#cccccc", "#000000", "#333333", "#666666"])
        self.assertEqual(self.palette("shades", "#333333"), ["#cccccc", "#000000", "#333333", "#666666", "#999999"])
        self.assertEqual(self.palette("shades", "#999999"), ["#333333", "#666666", "#999999", "#cccccc", "#ffffff"])
        self.assertEqual(self.palette("shades", "#cccccc"), ["#666666", "#999999", "#cccccc", "#ffffff", "#333333"])

    def test_other_brightness_turns_at_60_percent(self):
        self.assertEqual(self.palette("triad", "#990000")[1], "#003300")
        self.assertEqual(self.palette("triad", "#980000")[1], "#00fe00")
        self.assertEqual(self.palette("triad", "#000000")[1], "#666666")

    def test_hue_passes_360(self):
        self.assertEqual(
            self.palette("analogous", "#ff0000"),
            ["#ff00ff", "#ff0080", "#ff0000", "#ff8000", "#ffff00"],
        )
        self.assertEqual(
            self.palette("analogous", "#ff00ff"),
            ["#0000ff", "#8000ff", "#ff00ff", "#ff0080", "#ff0000"],
        )
        self.assertEqual(self.palette("triad", "#0000ff")[4], "#00ff00")

    def test_gray_gives_only_grays(self):
        for rule in self.js("Object.keys(RULES)"):
            for base in ("#000000", "#808080", "#ffffff"):
                for color in self.palette(rule, base):
                    self.assertEqual(len({color[1:3], color[3:5], color[5:7]}), 1, (rule, base, color))

    def test_base_is_exactly_the_middle_swatch(self):
        wrong = self.js(
            """(() => {
              const wrong = [];
              for (let n = 0; n <= 0xffffff; n += 4099) {
                const hex = "#" + n.toString(16).padStart(6, "0");
                for (const rule of Object.keys(RULES)) {
                  const colors = palette(rule, parseHex(hex)).map(toHex);
                  if (colors.length !== 5 || colors[2] !== hex) wrong.push([rule, hex, colors]);
                }
              }
              return wrong;
            })()"""
        )
        self.assertEqual(wrong, [])

    def test_hex_codes(self):
        for text in ("#ff6633", "ff6633", "#FF6633", "#f63", "f63", "  #ff6633 "):
            self.assertEqual(self.js(f"toHex(parseHex({json.dumps(text)}))"), "#ff6633", text)

    def test_wrong_input_is_refused(self):
        for text in ("", " ", "#", "#12345", "#1234567", "ff", "##ff6633", "#gg6633", "ff 663", "red"):
            self.assertIsNone(self.js(f"parseHex({json.dumps(text)})"), text)


class PageLoadsNothingTests(unittest.TestCase):
    def test_nothing_from_elsewhere(self):
        page = PAGE.read_text(encoding="utf-8")
        self.assertNotRegex(page, r"(?i)https?:|\b(src|srcset|href)\s*=|url\(|@import|\bimport\b|fetch\(|XMLHttpRequest")
        self.assertIn("default-src 'none'", page)


if __name__ == "__main__":
    unittest.main()
