
import json
import threading
import urllib.request
from http.server import HTTPServer

from app import AppHandler


def test_health():
    server = HTTPServer(("127.0.0.1", 0), AppHandler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    try:
        url = f"http://127.0.0.1:{server.server_port}/health"
        response = urllib.request.urlopen(url)
        data = json.loads(response.read())

        assert response.status == 200
        assert data["status"] == "ok"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()


def test_version():
    server = HTTPServer(("127.0.0.1", 0), AppHandler)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    try:
        url = f"http://127.0.0.1:{server.server_port}/version"
        response = urllib.request.urlopen(url)
        data = json.loads(response.read())

        assert response.status == 200
        assert data["version"] == "1.0"
    finally:
        server.shutdown()
        thread.join()
        server.server_close()
