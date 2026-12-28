
import socket
import os

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5000))

print("1. Send Text")
print("2. Send File")

choice = input("Enter your choice: ")

if choice == "1":
    client.sendall(b"TEXT")

    message = input("Enter message: ")
    client.sendall(message.encode())

elif choice == "2":
    client.sendall(b"FILE")

    filename = input("Enter file path: ")

    with open(filename, "rb") as file:
        data = file.read()

    client.sendall(os.path.basename(filename).encode())
    client.sendall(str(len(data)).encode())
    client.sendall(data)

response = client.recv(1024).decode()

print("Server Response:", response)

client.close()
        
