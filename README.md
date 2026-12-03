# radix

Convert integers between number bases, from 2 to 36. Give it a number and it prints binary, octal, decimal and hexadecimal side by side, or only the base you ask for. Works with integers of any size. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install radix
```

## Usage

```bash
radix 255              # Decimal to bin, oct, dec, hex
radix 0xff             # Hexadecimal input by prefix
radix 0b101010         # Binary input by prefix
radix -t 2 255         # Only binary: 11111111
radix -f 16 -t 10 ff   # Hexadecimal to decimal: 255
radix -f 36 -t 10 zz   # Base 36 to decimal: 1295
radix -t 16 -42        # Negative numbers keep their sign
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
-f BASE           Base the input is written in (default: by prefix)
-t BASE           Print only this base
```

## Output

A four row table (bin, oct, dec, hex) per number, or one value per line with -t. Digits above 9 are lowercase letters. Exit code 0 on success, 1 on a number that is not valid in its base.

## Notes

- Prefixes 0b, 0o and 0x select bases 2, 8 and 16 when -f is absent.
- Output never carries a prefix, so it can be piped into anything.
- Born from matrix and its --hex, --bin and --dec rain.

## Tests

```bash
python -m unittest discover -s test -v
```
