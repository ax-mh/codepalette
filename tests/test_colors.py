import unittest

from codepalette import contrast_ratio, hex_to_rgb, rgb_to_hex


class ColorTests(unittest.TestCase):
    def test_roundtrip(self):
        self.assertEqual(hex_to_rgb("#7c8cff"), (124, 140, 255))
        self.assertEqual(rgb_to_hex((124, 140, 255)), "#7c8cff")
        self.assertEqual(hex_to_rgb("fff"), (255, 255, 255))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            hex_to_rgb("#12345")
        with self.assertRaises(ValueError):
            rgb_to_hex((256, 0, 0))

    def test_contrast(self):
        self.assertEqual(contrast_ratio("#000000", "#ffffff"), 21.0)
        self.assertEqual(contrast_ratio("#777777", "#777777"), 1.0)


if __name__ == "__main__":
    unittest.main()
