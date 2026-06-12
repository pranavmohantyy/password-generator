import random
import string
import argparse

def generate_password(length=12, use_symbols=False):
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a secure password.')
    parser.add_argument('--length', type=int, default=12, help='Length of the password')
    parser.add_argument('--symbols', action='store_true', help='Include special characters')
    parser.add_argument('--count', type=int, default=1, help='Number of passwords to generate')
    args = parser.parse_args()

    for _ in range(args.count):
        print(generate_password(args.length, args.symbols))