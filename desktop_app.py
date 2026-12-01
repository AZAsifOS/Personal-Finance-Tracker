import threading
import time
import urllib.request
import webview
from app import app
from werkzeug.serving import make_server

HOST = "127.0.0.1"
PORT = 5000

class LocalServer(threading.Thread):
    def __init__(self):
        super().__init__(daemon=True)
        self.server = make_server(HOST, PORT, app)

    def run(self):
        self.server.serve_forever()

    def stop(self):
        self.server.shutdown()

if __name__ == "__main__":
    server = LocalServer()
    server.start()
    url = f"http://{HOST}:{PORT}"
    for _ in range(100):
        try:
            urllib.request.urlopen(url + "/health", timeout=1).read()
            break
        except Exception:
            time.sleep(0.1)
    window = webview.create_window(
        "My Finance — Personal Tracker", url,
        width=1280, height=820, min_size=(900, 600),
    )
    try:
        webview.start()
    finally:
        server.stop()
