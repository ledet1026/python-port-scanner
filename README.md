# python-port-scanner
A multithreaded Python port scanner that scans common or custom port ranges on a target host using sockets and threading. Useful for learning networking and basic cybersecurity concepts.

The scanner can:
- Scan common well-known ports
- Scan a custom range of ports
- Use multithreading for faster scanning
- Handle invalid hostnames and errors

 This tool is for educational purposes only. Do NOT scan systems without permission.

---

## Features
- Multithreaded port scanning
- Scan common ports (21, 22, 23, 25, 53, 80, 110, 443, 445, 3389)
- Scan custom port range (0–65535)
- Input validation for port range
- Fast scanning using Python threading
- Error handling for invalid domain/IP
- 

  ## Requirements
- Python 3.x
- No external libraries required (uses built-in modules: `socket`, `threading`, `time`)

---

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/ledet1026/python-port-scanner.git

2 Navigate into the folder:

cd python-port-scanner


3 Run the program:

python main.py

