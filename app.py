from flask import Flask, render_template, jsonify
from pathlib import Path
import sys

def resource_path(relative_path):
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    return base / relative_path

app = Flask(
    __name__,
    template_folder=str(resource_path("templates")),
    static_folder=str(resource_path("static")),
    static_url_path="/static",
)
app.config["SECRET_KEY"] = "local-personal-finance-tracker"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/health")
def health():
    return jsonify({"status": "ok", "app": "Personal Finance Tracker", "phase": 3})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)
