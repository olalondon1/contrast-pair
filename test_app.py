from unittest import TestCase
from app import ratio


class Contrast(TestCase):
    def test_extremes(self):
        self.assertAlmostEqual(ratio("000000", "#ffffff"), 21)
        self.assertEqual(ratio("ddeeff", "DDEEFF"), 1)

    def test_boundary(self):
        self.assertLess(ratio("777777", "ffffff"), 4.5)
        self.assertGreater(ratio("767676", "ffffff"), 4.5)

    def test_order(self):
        self.assertEqual(ratio("aabbcc", "102030"), ratio("102030", "aabbcc"))

    def test_bad_colour(self):
        for bad in ["fff", "GG0000", "000000ff", "##123456"]:
            with self.assertRaises(ValueError):
                ratio(bad, "ffffff")
