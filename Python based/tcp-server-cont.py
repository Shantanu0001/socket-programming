import socket

HOST='127.0.0.1'
PORT=5000

server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen(1)

print("Server is listening")

conn,addr=server.accept()
print(f"Connected by {addr}")

while True:
    data = conn.recv(1024).decode()
    if not data or data.lower() == 'exit':
        print("Client disconnected")
    
    print("Client:",data)
    message=input("you:")
    conn.send(message.encode())

    if message.lower() == 'exit':
        break

conn.close()
server.close()