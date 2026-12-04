import os
import threading
import time
import urllib.request
from pathlib import Path

import webview
from app import app
from werkzeug.serving import make_server

HOST = "127.0.0.1"
PORT = 5000


def get_storage_path():
    """Return a stable, writable location for the desktop app's WebView profile."""
    app_data = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    storage_path = app_data / "MyFinance" / "WebViewData"
    storage_path.mkdir(parents=True, exist_ok=True)
    return str(storage_path)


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
    else:
        server.stop()
        raise RuntimeError("My Finance local server could not start on port 5000.")

    webview.create_window(
        "My Finance — Personal Tracker",
        url,
        width=1280,
        height=820,
        min_size=(900, 600),
    )

    try:
        # IMPORTANT: pywebview defaults to private mode. In private mode,
        # IndexedDB/local storage are cleared when the window closes.
        # Keep one persistent WebView profile in the user's Windows AppData.
        webview.start(
            private_mode=False,
            storage_path=get_storage_path(),
        )
    finally:
        server.stop()
