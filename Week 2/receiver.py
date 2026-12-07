
import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    print("Waiting for a local connection...")

    connection, address = server.accept()

    with connection:
        print("Connected:", address)
        data = connection.recv(1024)

        print("Received message:", data.decode("utf-8"))

