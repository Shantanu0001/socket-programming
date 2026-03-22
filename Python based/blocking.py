import socket

HOST="0.0.0.0"
PORT=9000

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((HOST,PORT))
    s.listen()

    print("Server listening..")

    conn,addr=s.accept()
    print(f"Connected by {addr}")

    while True:
        print("Waiting for data")
        data=conn.recv(1024)

        if not data:
            break
        
        print("Received:",data.decode())
        conn.sendall(b"Echo:"+data)
    
    conn.close()