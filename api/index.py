from flask import Flask, jsonify, send_from_directory
from datetime import datetime
import json
import os

app = Flask(__name__)

# 使用 /tmp 目录存储状态（Vercel 只读文件系统）
STATE_FILE = "/tmp/star_state.json"

def load_state():
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r") as f:
                return json.load(f)
        except:
            pass
    return {
        "state": "idle",
        "detail": "等待任务中...",
        "progress": 0,
        "updated_at": datetime.now().isoformat()
    }

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify(load_state())

@app.route('/api/set/<state>', methods=['POST'])
def set_state_route(state):
    from flask import request
    data = request.get_json() or {}
    new_state = {
        "state": state,
        "detail": data.get('detail', ''),
        "progress": data.get('progress', 0),
        "updated_at": datetime.now().isoformat()
    }
    with open(STATE_FILE, "w") as f:
        json.dump(new_state, f)
    return jsonify(new_state)

# 健康检查
@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})
