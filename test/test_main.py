#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.core.bases import check_base, parse, table, to_base


class TestRadix(unittest.TestCase):

    def test_parse_decimal(self):
        self.assertEqual(parse("255"), 255)

    def test_parse_prefixes(self):
        self.assertEqual(parse("0xff"), 255)
        self.assertEqual(parse("0b1010"), 10)
        self.assertEqual(parse("0o17"), 15)
        self.assertEqual(parse("0XFF"), 255)

    def test_parse_explicit_base(self):
        self.assertEqual(parse("ff", 16), 255)
        self.assertEqual(parse("0xff", 16), 255)
        self.assertEqual(parse("zz", 36), 1295)

    def test_prefix_letters_are_digits_in_other_bases(self):
        # In base 16, "0b1" is the digits 0, b, 1.
        self.assertEqual(parse("0b1", 16), 177)

    def test_parse_negative(self):
        self.assertEqual(parse("-0x10"), -16)
        self.assertEqual(parse("-42"), -42)

    def test_parse_rejects_bad_digits(self):
        for text, base in (("12", 2), ("xyz", None), ("", None), ("0x", None)):
            with self.assertRaises(ValueError):
                parse(text, base)

    def test_to_base(self):
        self.assertEqual(to_base(255, 2), "11111111")
        self.assertEqual(to_base(255, 16), "ff")
        self.assertEqual(to_base(1295, 36), "zz")
        self.assertEqual(to_base(0, 7), "0")
        self.assertEqual(to_base(-16, 16), "-10")

    def test_round_trip_for_every_base(self):
        for base in range(2, 37):
            for number in (0, 1, 35, 36, 12345678901234567890):
                self.assertEqual(parse(to_base(number, base), base), number)

    def test_table(self):
        self.assertEqual(
            table(10),
            [("bin", "1010"), ("oct", "12"), ("dec", "10"), ("hex", "a")],
        )

    def test_check_base_limits(self):
        for base in (1, 37, 0, -2):
            with self.assertRaises(ValueError):
                check_base(base)


if __name__ == "__main__":
    unittest.main()
