"""Improved client: authenticated encryption and JSON message framing."""

import socket

import os

import json

import base64

import struct

from cryptography.hazmat.primitives import serialization, hashes

from cryptography.hazmat.primitives.asymmetric import padding

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encode_base64(buffer):
    return base64.b64encode(buffer).decode()


def main():
    # Run the lab workflow only when this script is executed directly.
    with open("public_key.pem", "rb") as key_file:
        public_key = serialization.load_pem_public_key(key_file.read())

    message = input("Message to send: ").encode()

    session_key = AESGCM.generate_key(bit_length=256)

    nonce = os.urandom(12)

    ciphertext = AESGCM(session_key).encrypt(nonce, message, None)

    wrapped_key = public_key.encrypt(
        session_key,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None),
    )

    packet = json.dumps({"key": encode_base64(wrapped_key), "nonce": encode_base64(nonce),
                          "ciphertext": encode_base64(ciphertext)}).encode()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect(("localhost", 65432))
        client_socket.sendall(struct.pack(">I", len(packet)) + packet)

    print(f"Sent {len(packet)} bytes (encrypted).")

if __name__ == "__main__":
    main()
