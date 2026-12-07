
import socket

HOST = "127.0.0.1"
PORT = 5000

message = input("Enter a test message: ")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(message.encode("utf-8"))

print("Message sent successfully.")

