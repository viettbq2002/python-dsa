import random

"""
encrypt using caesar cipher
key = 2
hey ->  jgn
"""

ALPHABET = "abcdefghijklmnopqrstuvwxyz"


def keygen():
    return random.randint(1, 25)


def encrypt(plaintext, key):
    ciphertext = ""
    for pt_char in plaintext:
        pt_char_index = ALPHABET.index(pt_char.lower())
        ct_char_index = (pt_char_index + key) % 26
        ciphertext += ALPHABET[ct_char_index]
    return ciphertext


def decrypt(ciphertext, key):
    plaintext = ""
    for ct_char in ciphertext:
        ct_char_index = ALPHABET.index(ct_char.lower())
        pt_char_index = (ct_char_index - key) % 26
        plaintext += ALPHABET[pt_char_index]
    return plaintext



def run():
    plaintext = input("plaintext: ")
    key = keygen()
    ciphertext = encrypt(plaintext, key)
    print("ciphertext: " + ciphertext + " " + str(key))
    print("decrypted text: " + decrypt(ciphertext, key))
