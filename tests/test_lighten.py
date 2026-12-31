import unittest

from codepalette import lighten


class LightenTests(unittest.TestCase):
    def test_lighten(self):
        self.assertEqual(lighten("#000000", 0.5), "#808080")
        self.assertEqual(lighten("#ff0000", 0.5), "#ff8080")
        self.assertEqual(lighten("#7c8cff", 1), "#ffffff")
        with self.assertRaises(ValueError):
            lighten("#000000", 2)
