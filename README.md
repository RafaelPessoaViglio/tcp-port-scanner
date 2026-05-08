# Network Port Scanner

A lightweight TCP port scanning utility written in Python.
This project provides a clean command-line interface for performing fast and flexible port enumeration against a specified target host.

---

## Overview

This tool performs TCP connection scans using standard socket communication. It allows security students, developers, and network administrators to quickly verify exposed services and identify reachable ports during testing or learning environments.

The project focuses on:

* Simplicity
* Readability
* Practical CLI usage
* Modular structure
* Professional workflow compatibility

---

## Features

* Command-line interface
* Single port scanning
* Port range scanning
* Custom port lists
* Default common service ports
* Adjustable connection timeout
* Clean terminal output
* Cross-platform compatibility

---

## Requirements

* Python 3.8+
* Standard Python libraries only (no external dependencies)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/network-port-scanner.git
cd network-port-scanner
```

(Optional) Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate      # Linux / macOS
venv\Scripts\activate         # Windows
```

---

## Usage

### Basic Scan

```bash
python scanner.py example.com
```

Scans a predefined list of common ports.

---

### Scan a Single Port

```bash
python scanner.py example.com -p 80
```

---

### Scan a Port Range

```bash
python scanner.py example.com -p 1-1000
```

---

### Scan Multiple Specific Ports

```bash
python scanner.py example.com -p 22,80,443
```

---

### Custom Timeout

```bash
python scanner.py example.com -p 1-1000 -t 0.2
```

---

## Example Output

```
Target: example.com
Ports: 1000
Started: 2026-05-08 15:30:12
----------------------------------------
80/tcp open
443/tcp open
----------------------------------------
Finished
Open ports: 2
```

---

## Project Structure

```
.
├── scanner.py
└── README.md
```

---

## How It Works

The scanner performs TCP connection attempts against each specified port using Python sockets. If a connection succeeds, the port is reported as open.

This method is comparable to a TCP connect scan commonly used in introductory network security exercises.

---

## Intended Use

This software is designed for:

* Educational purposes
* Personal lab environments
* Authorized security testing
* Network diagnostics

---

## Legal Notice

Use this tool **only** against systems you own or have explicit permission to test. Unauthorized scanning may violate laws or acceptable use policies.

---

## Future Improvements

* Concurrent scanning (multithreading)
* Service/banner detection
* Output export formats (JSON, CSV)
* Progress indicators
* IPv6 support

---

## Contributing

Contributions, suggestions, and improvements are welcome.
Please open an issue or submit a pull request.

---

## License

This project is released under the MIT License.
