#!/usr/bin/env python3
"""Star Office UI - Backend for Render"""

from flask import Flask, jsonify, send_from_directory
from datetime import datetime
import json
import os

app = Flask(__name__)

# Use /tmp for state (Render has ephemeral filesystem)
STATE_FILE = "/tmp/star_state.json"
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend")

# Default state
DEFAULT_STATE = {
    "state": "idle",
    "detail": "墨爪已就绪，等待指令中...",
    "progress": 0,
    "updated_at": datetime.now().isoformat()
}

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                return json.load(f)
        except:
            pass
    return dict(DEFAULT_STATE)

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

# Initialize state
if not os.path.exists(STATE_FILE):
    save_state(DEFAULT_STATE)

@app.route("/", methods=["GET"])
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/status", methods=["GET"])
def get_status():
    return jsonify(load_state())

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
