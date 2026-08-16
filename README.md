# Network Security Scanner

A defensive Python utility for authorized lab environments. It performs basic TCP port checks and records the results in JSON.

## Purpose
This project demonstrates Python scripting, TCP/IP fundamentals, network scanning, and security reporting.

## Usage
Run only against systems you own or are explicitly authorized to test:

```bash
python3 scanner.py 127.0.0.1
```

Optional ports:

```bash
python3 scanner.py 127.0.0.1 --ports 22,80,443
```

## Skills Demonstrated
- Python
- TCP/IP
- Network scanning
- Linux CLI
- Basic security reporting

## Safety
Use only on localhost, your own lab, or an authorized assessment target.
