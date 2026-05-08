import socket
import argparse
from datetime import datetime

DEFAULT_PORTS = [
    21, 22, 23, 25, 53, 80, 110, 139,
    143, 443, 445, 3306, 3389, 8080, 8443
]


def parse_ports(port_argument):
    if not port_argument:
        return DEFAULT_PORTS

    if "-" in port_argument:
        start, end = port_argument.split("-")
        return range(int(start), int(end) + 1)

    elif "," in port_argument:
        return [int(p.strip()) for p in port_argument.split(",")]

    else:
        return [int(port_argument)]


def scan_port(host, port, timeout):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            result = s.connect_ex((host, port))
            if result == 0:
                return True
    except:
        pass
    return False


def run_scan(host, ports, timeout):
    ports = list(ports)

    print(f"\nTarget: {host}")
    print(f"Ports: {len(ports)}")
    print(f"Started: {datetime.now()}")
    print("-" * 40)

    open_ports = []

    for port in ports:
        if scan_port(host, port, timeout):
            print(f"{port}/tcp open")
            open_ports.append(port)

    print("-" * 40)
    print("Finished")
    print(f"Open ports: {len(open_ports)}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("host", nargs="?")
    parser.add_argument("-p", "--ports")
    parser.add_argument("-t", "--timeout", type=float, default=0.5)

    args = parser.parse_args()

    if not args.host:
        args.host = input("Target host: ")

    ports = parse_ports(args.ports)

    run_scan(args.host, ports, args.timeout)


if __name__ == "__main__":
    main()