"""Command-line entry for the cryptography demo toolbox."""
from crypto_modules.classical import caesar_encrypt, caesar_decrypt, vigenere_encrypt, vigenere_decrypt
from crypto_modules.rsa_demo import generate_demo_keypair, encrypt_int, decrypt_int
from crypto_modules.hash_demo import sha256_hex, hmac_sha256_hex
from crypto_modules.attacks import common_modulus_attack, broadcast_attack


def show_menu():
    print("\n=== Crypto Demo Toolbox ===")
    print("1. Caesar cipher")
    print("2. Vigenere cipher")
    print("3. RSA demo")
    print("4. SHA256 / HMAC-SHA256")
    print("5. RSA common modulus attack demo")
    print("6. RSA broadcast attack demo")
    print("0. Exit")


def caesar_ui():
    text = input("Plaintext: ")
    shift = int(input("Shift: "))
    ct = caesar_encrypt(text, shift)
    print("Ciphertext:", ct)
    print("Decrypted:", caesar_decrypt(ct, shift))


def vigenere_ui():
    text = input("Plaintext: ")
    key = input("Key: ")
    ct = vigenere_encrypt(text, key)
    print("Ciphertext:", ct)
    print("Decrypted:", vigenere_decrypt(ct, key))


def rsa_ui():
    key = generate_demo_keypair()
    print(f"Demo key: n={key.n}, e={key.e}, d={key.d}")
    m = int(input(f"Input an integer message smaller than n ({key.n}): "))
    c = encrypt_int(m, key.n, key.e)
    print("Ciphertext:", c)
    print("Decrypted:", decrypt_int(c, key.n, key.d))


def hash_ui():
    msg = input("Message: ")
    key = input("HMAC key: ")
    print("SHA256:", sha256_hex(msg))
    print("HMAC-SHA256:", hmac_sha256_hex(key, msg))


def common_modulus_ui():
    n = 3233
    m = 42
    e1, e2 = 7, 11
    c1 = pow(m, e1, n)
    c2 = pow(m, e2, n)
    recovered = common_modulus_attack(c1, c2, e1, e2, n)
    print(f"n={n}, m={m}, e1={e1}, e2={e2}")
    print(f"c1={c1}, c2={c2}")
    print("Recovered message:", recovered)


def broadcast_ui():
    m, e = 42, 3
    moduli = [101 * 113, 103 * 107, 109 * 127]
    ciphertexts = [pow(m, e, n) for n in moduli]
    recovered = broadcast_attack(ciphertexts, moduli, e)
    print(f"m={m}, e={e}")
    print("moduli:", moduli)
    print("ciphertexts:", ciphertexts)
    print("Recovered message:", recovered)


def main():
    actions = {
        "1": caesar_ui,
        "2": vigenere_ui,
        "3": rsa_ui,
        "4": hash_ui,
        "5": common_modulus_ui,
        "6": broadcast_ui,
    }
    while True:
        show_menu()
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Bye.")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice.")
        else:
            try:
                action()
            except Exception as exc:
                print("Error:", exc)


if __name__ == "__main__":
    main()
