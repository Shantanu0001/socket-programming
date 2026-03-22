import socket
import select

HOST = "0.0.0.0"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(10)
    s.setblocking(False)

    inputs = [s]

    while True:
        readable, _, exceptional = select.select(inputs, [], inputs, 1.0)

        for se in readable:
            if se is s:
                conn, addr = s.accept()
                conn.setblocking(False)
                inputs.append(conn)
                print(f"[+] New client: {addr}")

            else:
                data = se.recv(4096)

                if data:
                    print(f"[>] {data.decode(errors='ignore')}")
                    se.sendall(data)   # echo back to client
                else:
                    print("[-] Client disconnected")
                    inputs.remove(se)
                    se.close()

        for se in exceptional:
            inputs.remove(se)
            se.close()