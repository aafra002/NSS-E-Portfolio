"""Local comparison of ciphertext modification in CFB and GCM modes."""

import os

from cryptography.exceptions import InvalidTag

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def main():
    # Run the lab workflow only when this script is executed directly.
    message = b"Transfer to Alice: GBP 100"

    key = os.urandom(32)

    iv = os.urandom(16)

    encryptor = Cipher(algorithms.AES(key), modes.CFB(iv)).encryptor()

    modified_cfb = bytearray(encryptor.update(message) + encryptor.finalize())

    amount_position = message.index(b"100")

    modified_cfb[amount_position] ^= ord("1") ^ ord("9")

    decryptor = Cipher(algorithms.AES(key), modes.CFB(iv)).decryptor()

    result = decryptor.update(bytes(modified_cfb)) + decryptor.finalize()

    print("CFB original :", message)

    print("CFB received :", result[:len(message)], "<- changed, no error raised")

    nonce = os.urandom(12)

    modified_gcm = bytearray(AESGCM(key).encrypt(nonce, message, None))

    modified_gcm[amount_position] ^= ord("1") ^ ord("9")

    try:
        AESGCM(key).decrypt(nonce, bytes(modified_gcm), None)
    except InvalidTag:
        print("GCM received : REJECTED - tampering detected")

if __name__ == "__main__":
    main()
