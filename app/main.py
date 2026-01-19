from flask import Flask, jsonify
import socket
from datetime import datetime

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
    "status": "ok",
    "service": "cloud-health-api",
    "hostname": socket.gethostname(),
    "timestamp": datetime.utcnow().isoformat() + "Z"
})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
