import socket

HOST = "127.0.0.1"
PORT = 9001

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

while True:
    msg = input("Message: ")
    if not msg:
        break
    s.send(msg.encode())
    data = s.recv(4096)
    print("Server:", data.decode())

s.close()