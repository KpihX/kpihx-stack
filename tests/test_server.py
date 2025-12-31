import sys
import os
import threading
import time
import socket

# Ensure src is importable
sys.path.insert(0, os.path.abspath("src"))

from kpihx_stack.server.server import MiniServer
from kpihx_stack.server.app import api


def start_server(max_requests=2):
    srv = MiniServer(port=0, app=api, max_requests=max_requests)
    thr = threading.Thread(target=srv.run, daemon=True)
    thr.start()
    # wait for bind
    timeout = time.time() + 5
    while srv.port == 0 and time.time() < timeout:
        time.sleep(0.01)
    if srv.port == 0:
        raise RuntimeError("Server failed to bind in time")
    return srv


def send_raw(host, port, raw_request):
    s = socket.socket()
    s.connect((host, port))
    s.sendall(raw_request.encode())
    resp = s.recv(65536).decode()
    s.close()
    return resp


def test_get_status_ok():
    srv = start_server(max_requests=1)
    host = srv.host
    port = srv.port

    req = "GET /status HTTP/1.1\r\nHost: localhost\r\n\r\n"
    resp = send_raw(host, port, req)
    assert "200 OK" in resp
    assert "OK" in resp


def test_post_not_allowed():
    srv = start_server(max_requests=1)
    host = srv.host
    port = srv.port

    req = "POST /status HTTP/1.1\r\nHost: localhost\r\nContent-Length: 0\r\n\r\n"
    resp = send_raw(host, port, req)
    assert "405 Method Not Allowed" in resp
