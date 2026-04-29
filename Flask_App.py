from flask import Flask, jsonify
import logging
import os

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

@app.route("/")
def home():
    app.logger.info("Home endpoint hit")
    return "DevOps Project Running 🚀"

@app.route("/health")
def health():
    return jsonify(status="UP"), 200

@app.route("/error")
def error():
    app.logger.error("Simulated error occurred!")
    return "Error generated", 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)