#!/usr/bin/env python3
import argparse
import json
import socket
from datetime import datetime

def scan_port(host, port, timeout=0.5):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        return sock.connect_ex((host, port)) == 0
    finally:
        sock.close()

def main():
    parser = argparse.ArgumentParser(description="Authorized TCP port scanner")
    parser.add_argument("host", help="Authorized target hostname/IP")
    parser.add_argument("--ports", default="22,80,443,8080",
                        help="Comma-separated TCP ports")
    args = parser.parse_args()

    ports = [int(p.strip()) for p in args.ports.split(",") if p.strip()]
    results = []

    for port in ports:
        status = "open" if scan_port(args.host, port) else "closed"
        print(f"{port:5} {status}")
        results.append({"port": port, "status": status})

    report = {
        "target": args.host,
        "timestamp_utc": datetime.utcnow().isoformat() + "Z",
        "results": results
    }

    with open("scan_report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print("\nReport saved to scan_report.json")

if __name__ == "__main__":
    main()
