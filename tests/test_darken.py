import unittest

from codepalette import darken


class LightenTests(unittest.TestCase):
    def test_darken(self):
        self.assertEqual(darken("#ffffff", 0.5), "#7f7f7f")  # bug: should be #808080
        self.assertEqual(darken("#7c8cff", 1), "#000000")
        with self.assertRaises(ValueError):
            darken("#ffffff", 2)
