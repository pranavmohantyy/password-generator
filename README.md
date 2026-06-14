# Password Generator

A simple CLI tool to generate secure passwords with customizable options.

## Usage

To generate a password, run:
```
python main.py --length 16 --symbols --no-ambiguous
```

### Options:
- `--length`: Length of the password (default: 12)
- `--symbols`: Include symbols in the password
- `--no-ambiguous`: Avoid ambiguous characters (like 0, O, l, 1)

### Example
```
python main.py --length 12 --symbols
Generated password: aB3$gH8@kLz
Strength: strong
```