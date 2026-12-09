import unittest

from codepalette import is_light


class IsLightTests(unittest.TestCase):
    def test_is_light(self):
        self.assertTrue(is_light("#ffffff"))
        self.assertFalse(is_light("#000000"))
