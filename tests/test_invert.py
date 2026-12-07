import unittest

from codepalette import invert


class InvertTests(unittest.TestCase):
    def test_invert(self):
        self.assertEqual(invert("#000000"), "#ffffff")
        self.assertEqual(invert("#7c8cff"), "#837300")
