"""Classical cipher utilities: Caesar and Vigenere."""

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def _shift_char(ch: str, shift: int) -> str:
    if ch.upper() not in ALPHABET:
        return ch
    base = ord('A') if ch.isupper() else ord('a')
    return chr((ord(ch) - base + shift) % 26 + base)


def caesar_encrypt(text: str, shift: int) -> str:
    return ''.join(_shift_char(ch, shift) for ch in text)


def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)


def vigenere_encrypt(text: str, key: str) -> str:
    shifts = [ALPHABET.index(c) for c in key.upper() if c in ALPHABET]
    if not shifts:
        raise ValueError("Key must contain at least one English letter.")
    out = []
    j = 0
    for ch in text:
        if ch.upper() in ALPHABET:
            out.append(_shift_char(ch, shifts[j % len(shifts)]))
            j += 1
        else:
            out.append(ch)
    return ''.join(out)


def vigenere_decrypt(text: str, key: str) -> str:
    shifts = [ALPHABET.index(c) for c in key.upper() if c in ALPHABET]
    if not shifts:
        raise ValueError("Key must contain at least one English letter.")
    out = []
    j = 0
    for ch in text:
        if ch.upper() in ALPHABET:
            out.append(_shift_char(ch, -shifts[j % len(shifts)]))
            j += 1
        else:
            out.append(ch)
    return ''.join(out)
