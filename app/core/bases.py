#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Integer conversion between number bases 2 to 36."""

from typing import List, Optional, Tuple

DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"
PREFIXES = {"0b": 2, "0o": 8, "0x": 16}
COMMON_BASES = (("bin", 2), ("oct", 8), ("dec", 10), ("hex", 16))


def check_base(base: int) -> int:
    """Return the base when it is usable, else raise ValueError."""
    if not 2 <= base <= len(DIGITS):
        raise ValueError(f"base must be between 2 and 36, got {base}")
    return base


def parse(text: str, base: Optional[int] = None) -> int:
    """Read an integer written in the given base.

    Without a base, the 0b, 0o and 0x prefixes pick it; plain digits
    are decimal.
    """
    cleaned = text.strip().lower()
    sign = -1 if cleaned.startswith("-") else 1
    if cleaned[:1] in ("-", "+"):
        cleaned = cleaned[1:]
    prefix = cleaned[:2]
    if base is None:
        base = PREFIXES.get(prefix, 10)
    check_base(base)
    if PREFIXES.get(prefix) == base:
        cleaned = cleaned[2:]
    try:
        return sign * int(cleaned, base)
    except ValueError:
        raise ValueError(
            f"'{text}' is not a valid base {base} number"
        ) from None


def to_base(number: int, base: int) -> str:
    """Write an integer in the given base, lowercase, without a prefix."""
    check_base(base)
    if number == 0:
        return "0"
    digits = []
    remaining = abs(number)
    while remaining:
        remaining, digit = divmod(remaining, base)
        digits.append(DIGITS[digit])
    sign = "-" if number < 0 else ""
    return sign + "".join(reversed(digits))


def table(number: int) -> List[Tuple[str, str]]:
    """The number in binary, octal, decimal and hexadecimal."""
    return [(label, to_base(number, base)) for label, base in COMMON_BASES]
