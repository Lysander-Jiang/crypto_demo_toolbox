"""Small RSA demo implementation for teaching. Do not use for production."""
from __future__ import annotations
from dataclasses import dataclass
from math import gcd, isqrt


@dataclass
class RSAKeyPair:
    n: int
    e: int
    d: int
    p: int
    q: int


def egcd(a: int, b: int):
    if b == 0:
        return a, 1, 0
    g, x1, y1 = egcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def invmod(a: int, m: int) -> int:
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError(f"{a} has no inverse modulo {m}")
    return x % m


def generate_demo_keypair(p: int = 3557, q: int = 2579, e: int = 65537) -> RSAKeyPair:
    if p == q:
        raise ValueError("p and q must be different primes in this demo.")
    n = p * q
    phi = (p - 1) * (q - 1)
    if gcd(e, phi) != 1:
        raise ValueError("e must be coprime with phi(n).")
    d = invmod(e, phi)
    return RSAKeyPair(n=n, e=e, d=d, p=p, q=q)


def text_to_int(text: str) -> int:
    return int.from_bytes(text.encode('utf-8'), 'big')


def int_to_text(value: int) -> str:
    if value == 0:
        return ''
    length = (value.bit_length() + 7) // 8
    return value.to_bytes(length, 'big').decode('utf-8', errors='replace')


def encrypt_int(m: int, n: int, e: int) -> int:
    if not (0 <= m < n):
        raise ValueError("Message integer must satisfy 0 <= m < n.")
    return pow(m, e, n)


def decrypt_int(c: int, n: int, d: int) -> int:
    return pow(c, d, n)


def crt_pair(a1: int, n1: int, a2: int, n2: int) -> tuple[int, int]:
    if gcd(n1, n2) != 1:
        raise ValueError("Moduli must be coprime.")
    m1 = invmod(n1, n2)
    m2 = invmod(n2, n1)
    n = n1 * n2
    x = (a1 * n2 * m2 + a2 * n1 * m1) % n
    return x, n


def integer_nth_root(value: int, n: int) -> int:
    if value < 0:
        raise ValueError("value must be non-negative")
    lo, hi = 0, 1
    while hi ** n <= value:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** n <= value:
            lo = mid
        else:
            hi = mid
    return lo
