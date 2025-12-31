import threading
import time

from kpihx_stack.server.server import MiniServer
from kpihx_stack.server.app import api
from kpihx_stack.client.client import get


def start_server(max_requests=1):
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


def test_client_get():
    srv = start_server(max_requests=1)
    url = f"http://{srv.host}:{srv.port}/status"
    resp = get(url)
    assert "200 OK" in resp
    assert "OK" in resp
