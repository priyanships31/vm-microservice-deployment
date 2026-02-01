# Flask Microservices (Service A & Service B)

This project demonstrates two Flask microservices communicating over HTTP
using a host-only VirtualBox network.

## Services

### Service A (NLP)
- Port: 5000
- Endpoint: /analyze
- Accepts text input
- Sends acknowledgement request to Service B

### Service B
- Port: 5001
- Endpoint: /send
- Forwards request to Service A
- Endpoint: /ack
- Receives acknowledgement from Service A

## Network Setup

- VM1 (Service A): 192.168.56.101
- VM2 (Service B): 192.168.56.102
- Adapter: Host-only

## Run Instructions

### Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
