import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "RPC",
    139: "NetBIOS",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3389: "RDP",
    8000: "HTTP-Alt",
    8080: "HTTP-Proxy",
}

def scan_port(target: str, port: int, timeout: float = 0.5) -> tuple[int, bool]:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((target, port))
        return port, result == 0
    finally:
        sock.close()

def main() -> None:
    target = input("Enter target IP or hostname: ").strip()
    open_ports = []

    print(f"Scanning {target} ...")

    with ThreadPoolExecutor(max_workers=50) as executor:
        futures = [executor.submit(scan_port, target, port) for port in PORTS]

        for future in as_completed(futures):
            port, is_open = future.result()
            if is_open:
                open_ports.append(port)

    open_ports.sort()

    print("\nOpen ports:")
    for port in open_ports:
        print(f"{port:<5} {PORTS.get(port, 'Unknown')}")

if __name__ == "__main__":
    main()