from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

SERVICE_A_URL = "http://192.168.56.101:5000/analyze"

@app.route('/send', methods=['POST'])
def send():
    response = requests.post(SERVICE_A_URL, json=request.json)
    return jsonify({
        "service": "Service B",
        "response_from_service_a": response.json()
    })

@app.route('/ack', methods=['POST'])
def ack():
    return jsonify({
        "service": "Service B",
        "message": "Acknowledgement received from Service A"
    })

app.run(host="0.0.0.0", port=5001)
