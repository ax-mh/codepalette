import unittest

from codepalette import darken, lighten, mix


class MixTests(unittest.TestCase):
    def test_even_blend_by_default(self):
        self.assertEqual(mix("#ff0000", "#0000ff"), "#800080")
        self.assertEqual(mix("#102030", "#304050"), "#203040")

    def test_amount_moves_from_first_to_second(self):
        self.assertEqual(mix("#000000", "#ff6432", 0.2), "#33140a")
        self.assertEqual(mix("#ff6432", "#000000", 0.2), "#cc5028")

    def test_ends(self):
        self.assertEqual(mix("#7c8cff", "#102030", 0), "#7c8cff")
        self.assertEqual(mix("#7c8cff", "#102030", 1), "#102030")

    def test_agrees_with_lighten_and_darken(self):
        self.assertEqual(mix("#7c8cff", "#ffffff", 0.3), lighten("#7c8cff", 0.3))
        self.assertEqual(mix("#7c8cff", "#000000", 0.3), darken("#7c8cff", 0.3))

    def test_short_hex(self):
        self.assertEqual(mix("fff", "#000", 1), "#000000")
        self.assertEqual(mix("fff", "#000", 0), "#ffffff")

    def test_amount_out_of_range(self):
        for amount in (-0.1, 1.1):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                mix("#000000", "#ffffff", amount)

    def test_invalid_color(self):
        with self.assertRaises(ValueError):
            mix("#12345", "#ffffff")
        with self.assertRaises(ValueError):
            mix("#ffffff", "#12345")
