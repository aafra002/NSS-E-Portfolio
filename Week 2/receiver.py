"""Original lab server. Pickle deserialisation is unsafe for untrusted input; use only in the local lab."""

import socket

import pickle

from cryptography.hazmat.primitives import serialization, hashes

from cryptography.hazmat.primitives.asymmetric import padding

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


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
            buffer = b""
            while True:
                received_chunk = connection.recv(4096)
                if not received_chunk:
                    break
                buffer += received_chunk

    wrapped_key, iv, encrypted_message = pickle.loads(buffer)

    session_key = private_key.decrypt(
        wrapped_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    cipher = Cipher(algorithms.AES(session_key), modes.CFB(iv))

    decryptor = cipher.decryptor()

    message = decryptor.update(encrypted_message) + decryptor.finalize()

    print("Decrypted message:", message.decode())

if __name__ == "__main__":
    main()
