import socket
import select

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(('0.0.0.0', 9001))
server.listen(1000)
server.setblocking(False)

epoll = select.epoll()
epoll.register(server.fileno(), select.EPOLLIN)

connections = {}
buffers = {}

try:
    while True:
        events = epoll.poll(1)

        for fd, event in events:

            if fd == server.fileno():
                conn, addr = server.accept()
                conn.setblocking(False)

                epoll.register(conn.fileno(), select.EPOLLIN)

                connections[conn.fileno()] = conn
                buffers[conn.fileno()] = b''

                print("Connected:", addr)

            elif event & select.EPOLLIN:
                data = connections[fd].recv(1024)

                if data:
                    buffers[fd] += data
                    epoll.modify(fd, select.EPOLLOUT)
                else:
                    epoll.unregister(fd)
                    connections[fd].close()
                    del connections[fd]

            elif event & select.EPOLLOUT:
                sent = connections[fd].send(buffers[fd])
                buffers[fd] = buffers[fd][sent:]
                epoll.modify(fd, select.EPOLLIN)

finally:
    epoll.unregister(server.fileno())
    epoll.close()
    server.close()