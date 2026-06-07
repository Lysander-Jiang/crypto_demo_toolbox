"""Educational RSA attack demonstrations."""
from math import gcd
from .rsa_demo import crt_pair, integer_nth_root, invmod


def common_modulus_attack(c1: int, c2: int, e1: int, e2: int, n: int) -> int:
    """Recover m when the same RSA modulus encrypts m using coprime exponents."""
    def egcd(a: int, b: int):
        if b == 0:
            return a, 1, 0
        g, x1, y1 = egcd(b, a % b)
        return g, y1, x1 - (a // b) * y1

    g, s, t = egcd(e1, e2)
    if g != 1:
        raise ValueError("e1 and e2 must be coprime.")

    def pow_signed(base: int, exp: int, mod: int) -> int:
        if exp >= 0:
            return pow(base, exp, mod)
        return pow(invmod(base, mod), -exp, mod)

    return (pow_signed(c1, s, n) * pow_signed(c2, t, n)) % n


def broadcast_attack(ciphertexts: list[int], moduli: list[int], e: int = 3) -> int:
    """Håstad broadcast attack for small exponent e and pairwise-coprime moduli."""
    if len(ciphertexts) != len(moduli) or len(ciphertexts) < e:
        raise ValueError("Need at least e ciphertext/modulus pairs.")
    x, n_prod = ciphertexts[0], moduli[0]
    for c, n in zip(ciphertexts[1:], moduli[1:]):
        if gcd(n_prod, n) != 1:
            raise ValueError("Moduli must be pairwise coprime.")
        x, n_prod = crt_pair(x, n_prod, c, n)
    root = integer_nth_root(x, e)
    if root ** e != x:
        raise ValueError("Exact e-th root not found; attack conditions are not satisfied.")
    return root
