import socket
import threading
from typing import Optional


class MiniServer:
    def __init__(self, host: str = "0.0.0.0", port: int = 9999, app=None, max_requests: Optional[int] = None, recv_buffer: int = 65536, verbose: bool = False):
        self.host = host
        self.port = port
        self.app = app
        self.max_requests = max_requests
        self.recv_buffer = recv_buffer
        self.verbose = verbose

    def handle_client(self, conn, addr):
        try:
            if self.verbose:
                print(f"Accepted connection from {addr}")
            request = conn.recv(self.recv_buffer).decode()
            if self.verbose:
                print("--- Request start ---")
                print(request)
                print("--- Request end ---")
            response = self.app(request)
            if self.verbose:
                print("--- Response start ---")
                print(response)
                print("--- Response end ---")
            conn.sendall(response.encode())
            if self.verbose:
                print(f"Connection {addr} handled and closed")
        finally:
            conn.close()

    def run(self):
        s = socket.socket()
        s.bind((self.host, self.port))
        # update actual port (useful when port=0 was passed)
        self.port = s.getsockname()[1]
        s.listen(self.max_requests)
        print(f"Serving on http://{self.host}:{self.port}")

        while True:
            conn, addr = s.accept()
            if self.verbose:
                print(f"Spawning thread for {addr}")
            threading.Thread(target=self.handle_client, args=(conn, addr)).start()
