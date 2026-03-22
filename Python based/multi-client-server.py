import socket,threading

def client(conn, addr):
    print(f"[+] {addr} connected")
    try:
        while True:
            data = conn.recv(4096)
            if not data:
                break
            conn.sendall(data.upper())
    except Exception as e:
        print(f'[!] {addr} error: {e}')
    finally:
        conn.close()
        print(f'[-] {addr} disconnected')


def main():
    HOST, PORT = '0.0.0.0', 9001

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((HOST, PORT))
    s.listen(100)

    print(f"[+] Server listening on {PORT}")

    while True:
        conn, addr = s.accept()
        t = threading.Thread(target=client, args=(conn, addr), daemon=True)
        t.start()
        print(f'[*] Active {threading.active_count()-1}')


if __name__ == "__main__":
    main()