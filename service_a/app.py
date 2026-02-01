from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

SERVICE_B_URL = "http://192.168.56.102:5001/ack"

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json(force=True)
    text = data.get("text", "")
    words = text.split()

    ack = requests.post(
        SERVICE_B_URL,
        json={"status": "processed by Service A"}
    )

    return jsonify({
        "service": "Service A (NLP)",
        "words": words,
        "word_count": len(words),
        "ack_from_service_b": ack.json()
    })


app.run(host="0.0.0.0", port=5000)
