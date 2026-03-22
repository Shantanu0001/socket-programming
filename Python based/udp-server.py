import socket

HOST='0.0.0.0'
PORT=9002

with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
    s.bind((HOST,PORT))
    print(f'UDP Server on {HOST}: {PORT}')

    while True:
        data,addr=s.recvfrom(4096)
        print(f'[>] {addr} : {data.decode()}')
        s.sendto(f'ACK : {data.decode()}'.encode(),addr)

        