
import socket
import os

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5000))
server.listen(1)

print("Server is waiting for connection...")

conn, addr = server.accept()
print("Connected to:", addr)

data_type = conn.recv(1024).decode()

if data_type == "TEXT":
    message = conn.recv(4096).decode()
    print("Received Message:", message)

elif data_type == "FILE":
    filename = conn.recv(1024).decode()
    filesize = int(conn.recv(1024).decode())

    with open("received_" + os.path.basename(filename), "wb") as file:
        remaining = filesize

        while remaining > 0:
            data = conn.recv(min(4096, remaining))
            if not data:
                raise ConnectionError("Transfer interrupted")

            file.write(data)
            remaining -= len(data)

    print("File received successfully!")

conn.sendall(b"Transfer completed successfully")

conn.close()        
server.close()
