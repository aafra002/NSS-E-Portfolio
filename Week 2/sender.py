"""Original lab client: RSA key wrapping and AES-CFB encryption. Local demonstration only."""

import socket

import os

import pickle

from cryptography.hazmat.primitives import serialization, hashes

from cryptography.hazmat.primitives.asymmetric import padding

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def main():
    # Run the lab workflow only when this script is executed directly.
    with open("public_key.pem", "rb") as key_file:
        public_key = serialization.load_pem_public_key(key_file.read())

    message = b"Hello from the secure sender! This is confidential."

    session_key = os.urandom(32)

    iv = os.urandom(16)

    cipher = Cipher(algorithms.AES(session_key), modes.CFB(iv))

    encryptor = cipher.encryptor()

    encrypted_message = encryptor.update(message) + encryptor.finalize()

    wrapped_key = public_key.encrypt(
        session_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    packet = pickle.dumps((wrapped_key, iv, encrypted_message))

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect(("localhost", 65432))
        client_socket.sendall(packet)

    print("Encrypted message sent!")

if __name__ == "__main__":
    main()
