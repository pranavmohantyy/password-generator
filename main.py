import random
import string
import argparse
import datetime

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
    if length >= 12 and (any(c.isdigit() for c in password) and any(c.islower() for c in password) and any(c.isupper() for c in password)):
        strength = "strong"
    elif length >= 8:
        strength = "medium"
    return strength


def save_password(password):
    with open('passwords.txt', 'a') as f:
        timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f'{timestamp}: {password}\n')


def main():
    parser = argparse.ArgumentParser(description='Generate secure passwords')
    parser.add_argument('--length', type=int, default=12, help='Length of the password')
    parser.add_argument('--symbols', action='store_true', help='Include symbols')
    parser.add_argument('--no-ambiguous', action='store_true', help='Remove ambiguous characters')
    parser.add_argument('--save', action='store_true', help='Save password to file')
    args = parser.parse_args()

    password = generate_password(args.length, args.symbols, args.no_ambiguous)
    print(f'Generated password: {password}')
    if args.save:
        save_password(password)
        print('Password saved!')


if __name__ == '__main__':
    main()