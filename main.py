import random
import string
import argparse

def generate_password(length=12, use_symbols=False):
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += string.punctuation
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

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a secure password.')
    parser.add_argument('--length', type=int, default=12, help='Length of the password')
    parser.add_argument('--symbols', action='store_true', help='Include special characters')
    args = parser.parse_args()
    password = generate_password(args.length, args.symbols)
    strength = check_password_strength(password)
    print(f'Generated Password: {password}')
    print(f'Strength: {strength}')