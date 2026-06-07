from crypto_modules.classical import caesar_encrypt, caesar_decrypt, vigenere_encrypt, vigenere_decrypt
from crypto_modules.rsa_demo import generate_demo_keypair, encrypt_int, decrypt_int
from crypto_modules.hash_demo import sha256_hex, hmac_sha256_hex
from crypto_modules.attacks import common_modulus_attack, broadcast_attack


def test_caesar():
    ct = caesar_encrypt("Attack at dawn", 3)
    assert ct == "Dwwdfn dw gdzq"
    assert caesar_decrypt(ct, 3) == "Attack at dawn"


def test_vigenere():
    ct = vigenere_encrypt("ATTACKATDAWN", "LEMON")
    assert ct == "LXFOPVEFRNHR"
    assert vigenere_decrypt(ct, "LEMON") == "ATTACKATDAWN"


def test_rsa_roundtrip():
    key = generate_demo_keypair()
    m = 123456
    c = encrypt_int(m, key.n, key.e)
    assert decrypt_int(c, key.n, key.d) == m


def test_hash():
    assert sha256_hex("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    assert len(hmac_sha256_hex("key", "message")) == 64


def test_common_modulus_attack():
    n = 3233
    m = 42
    e1, e2 = 7, 11
    c1, c2 = pow(m, e1, n), pow(m, e2, n)
    assert common_modulus_attack(c1, c2, e1, e2, n) == m


def test_broadcast_attack():
    m, e = 42, 3
    moduli = [101 * 113, 103 * 107, 109 * 127]
    ciphertexts = [pow(m, e, n) for n in moduli]
    assert broadcast_attack(ciphertexts, moduli, e) == m
