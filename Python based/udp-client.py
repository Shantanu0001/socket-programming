import socket

SERVER=('127.0.0.1',9002)

with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
    msg='Hello UDP!'
    s.sendto(msg.encode(),SERVER)

    s.settimeout(3)
    try:
        data,addr=s.recvfrom(4096)
        print(f'[<] Server:{data.decode()}')
    except socket.timeout:
        print('No response (timeout)')