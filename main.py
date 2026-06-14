import random
import string
import argparse

def generate_password(length=12, use_symbols=False, no_ambiguous=False):
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += string.punctuation
    if no_ambiguous:
        characters = characters.replace('0', '').replace('O', '').replace('l', '').replace('1', '')
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def check_password_strength(password):
    length = len(password)
    variety = set(password)
    strength = "weak"
    if length >= 12 and (any(c.isdigit() for c in password) and any(c in string.punctuation for c in password)):
        strength = "strong"
    elif length >= 8:
        strength = "medium"
    return strength


def main():
    parser = argparse.ArgumentParser(description='Generate a secure password.')
    parser.add_argument('--length', type=int, default=12, help='length of the password')
    parser.add_argument('--use-symbols', action='store_true', help='include symbols')
    parser.add_argument('--no-ambiguous', action='store_true', help='exclude ambiguous characters')
    args = parser.parse_args()

    password = generate_password(args.length, args.use_symbols, args.no_ambiguous)
    print(f'Generated password: {password}')


if __name__ == '__main__':
    main()