
from flask import Flask, jsonify
import os
import time
import hashlib
import socket

app = Flask(__name__)

PROVIDER = os.getenv("CLOUD_PROVIDER", "Local")
START_TIME = time.time()


@app.route("/")
def home():
    return jsonify({
        "project": "Multi-Cloud Deployment",
        "provider": PROVIDER,
        "status": "Online",
        "hostname": socket.gethostname()
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "provider": PROVIDER,
        "uptime_seconds": round(time.time() - START_TIME, 2)
    })


@app.route("/benchmark")
def benchmark():
    start = time.perf_counter()

    data = b"Multi-Cloud Performance Test"

    for _ in range(100000):
        data = hashlib.sha256(data).digest()

    execution_time = (time.perf_counter() - start) * 1000

    return jsonify({
        "provider": PROVIDER,
        "execution_time_ms": round(execution_time, 2),
        "iterations": 100000,
        "status": "success"
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000))
    )
