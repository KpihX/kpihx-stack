import socket
from typing import Tuple


def _parse_url(url: str) -> Tuple[str, int, str]:
    """Very small URL parser to extract host, port and path from http://host[:port]/path

    Returns (host, port, path). Defaults port to 9999 and path to '/'.
    """
    original = url
    if url.startswith("http://"):
        url = url[len("http://"):]
    elif url.startswith("https://"):
        url = url[len("https://"):]

    # split host[:port] and path
    if "/" in url:
        hostport, path = url.split("/", 1)
        path = "/" + path
    else:
        hostport = url
        path = "/"

    if ":" in hostport:
        host, port_str = hostport.split(":", 1)
        try:
            port = int(port_str)
        except ValueError:
            port = 9999
    else:
        host = hostport
        port = 9999

    host = host or "127.0.0.1"
    return host, port, path


def get(url: str) -> str:
    """Perform a simple HTTP GET over a raw TCP socket using a custom parser."""
    host, port, path = _parse_url(url)

    s = socket.socket()
    s.connect((host, port))

    req = f"GET {path} HTTP/1.1\r\nHost: {host}\r\n\r\n"
    s.sendall(req.encode())

    response = s.recv(65536).decode()
    s.close()
    return response