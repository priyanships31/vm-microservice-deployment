# Deployment Configuration

This project uses two Ubuntu Virtual Machines running on
a VirtualBox Host-Only network.

## Virtual Machines

### VM1
- Role: Service A (NLP)
- IP Address: 192.168.56.101
- Port: 5000

### VM2
- Role: Service B (Client / Acknowledgement)
- IP Address: 192.168.56.102
- Port: 5001

## Network Configuration
- Adapter Type: Host-Only
- Subnet: 192.168.56.0/24
- Communication: Direct VM-to-VM HTTP calls

## Notes
- Services bind to 0.0.0.0 to allow external access.
- Netplan configuration files are included for reference.
