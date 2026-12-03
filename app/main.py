#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.bases import check_base, parse, table, to_base
from app.utils.doc_reader import format_help, read_app_doc

NAME = "radix"


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(1)


def _base(flag: str, text: str) -> int:
    try:
        return check_base(int(text))
    except ValueError:
        _die(f"{flag} needs a base between 2 and 36, got: {text}")
    return 0


def main() -> int:
    args = sys.argv[1:]

    if not args or args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args[0] in ("-v", "--version"):
        print_version()
        return 0

    source = None
    target = None
    numbers = []
    index = 0
    while index < len(args):
        arg = args[index]
        if arg in ("-f", "-t"):
            index += 1
            if index >= len(args):
                _die(f"{arg} requires a base")
            if arg == "-f":
                source = _base(arg, args[index])
            else:
                target = _base(arg, args[index])
        else:
            numbers.append(arg)
        index += 1

    if not numbers:
        _die("no number given")

    try:
        values = [parse(number, source) for number in numbers]
    except ValueError as error:
        _die(str(error))

    for position, value in enumerate(values):
        if target is not None:
            print(to_base(value, target))
            continue
        if position:
            print()
        for label, digits in table(value):
            print(f"{label}  {digits}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
