import unittest

from codepalette import grayscale


class GrayscaleTests(unittest.TestCase):
    def test_grayscale(self):
        self.assertEqual(grayscale("#ffffff"), "#ffffff")
        self.assertEqual(grayscale("#000000"), "#000000")
        self.assertEqual(grayscale("#ff0000"), "#363636")
