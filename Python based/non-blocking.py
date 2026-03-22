import socket
import time

HOST="0.0.0.0"
PORT=9000

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((HOST,PORT))
    s.listen()

    s.setblocking(False)
    print("Server listening (nb)")
    conn=None

    while True:
        try:
            if conn is None:
                conn,addr=s.accept()
                conn.setblocking(False)
                print("Client connected:",addr)
            data=conn.recv(1024)
            if data:
                print("Received:",data.decode())
                conn.sendall(b"Echo:"+data)
        except BlockingIOError:
            pass
        print("Server still running")
        time.sleep(1)
