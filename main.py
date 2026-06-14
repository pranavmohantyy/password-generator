import random
import string
import argparse
import datetime


def generate_password(length=12, use_symbols=False, no_ambiguous=False):
    if length < 4:
        raise ValueError("Length must be at least 4")
    characters = string.ascii_letters + string.digits
    if use_symbols:
        characters += string.punctuation
    if no_ambiguous:
        characters = characters.replace('0', '').replace('O', '').replace('l', '').replace('1', '')
    if not characters:
        raise ValueError("At least one character set must be enabled")
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def check_password_strength(password):
    length = len(password)
    variety = set(password)
    strength = "weak"
    if length >= 12:
        ...