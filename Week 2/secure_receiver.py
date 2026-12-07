"""Improved server: bounded message framing and authenticated decryption."""

import socket

import json

import base64

import struct

from cryptography.exceptions import InvalidTag

from cryptography.hazmat.primitives import serialization, hashes

from cryptography.hazmat.primitives.asymmetric import padding

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MAX_SIZE = 64 * 1024

def read_exact(connection, byte_count):
    buffer = b""
    while len(buffer) < byte_count:
        received_chunk = connection.recv(byte_count - len(buffer))
        if not received_chunk:
            raise ConnectionError("Connection closed early")
        buffer += received_chunk
    return buffer


def main():
    # Run the lab workflow only when this script is executed directly.
    with open("private_key.pem", "rb") as key_file:
        private_key = serialization.load_pem_private_key(key_file.read(), password=None)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind(("localhost", 65432))
        server_socket.listen()
        print("Waiting for connection...")
        connection, client_address = server_socket.accept()
        with connection:
            print(f"Connected by {client_address}")
            (length,) = struct.unpack(">I", read_exact(connection, 4))
            if length > MAX_SIZE:
                raise ValueError(f"Payload too large ({length} bytes) - rejected")
            packet = json.loads(read_exact(connection, length))

    wrapped_key = base64.b64decode(packet["key"])

    nonce = base64.b64decode(packet["nonce"])

    ciphertext = base64.b64decode(packet["ciphertext"])

    session_key = private_key.decrypt(
        wrapped_key,
        padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                     algorithm=hashes.SHA256(), label=None),
    )

    try:
        message = AESGCM(session_key).decrypt(nonce, ciphertext, None)
        print("Decrypted message:", message.decode())
    except InvalidTag:
        print("REJECTED: message was modified in transit (authentication failed)")

if __name__ == "__main__":
    main()
