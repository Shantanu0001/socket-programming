import socket
from concurrent.futures import ThreadPoolExecutor

def handle(conn,addr):
    with conn:
        data=conn.recv(4096)
        if data:
            conn.sendall(data)

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as srv:
    srv.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
