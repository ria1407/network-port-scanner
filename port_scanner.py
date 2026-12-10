import socket
from datetime import datetime

print("=" * 45)
print("       NETWORK PORT SCANNER")
print("=" * 45)

target = "127.0.0.1"

services = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP Alternate"
}

open_ports = []

print(f"Target: {target}")
print(f"Scan started: {datetime.now()}")
print("-" * 45)

for port, service in services.items():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(1)
        result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port} ({service}): OPEN")
            open_ports.append(port)
        else:
            print(f"Port {port} ({service}): NOT OPEN")

print("-" * 45)
print("SCAN SUMMARY")
print(f"Total ports scanned: {len(services)}")
print(f"Open ports: {len(open_ports)}")
print(f"Open port list: {open_ports}")
print("Scan completed.")