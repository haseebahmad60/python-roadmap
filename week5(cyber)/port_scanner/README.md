# 🛡️ Python Port Scanner (Part 2)

A lightweight Python command-line utility built as part of the Python Roadmap (Week 5, Day 3). This tool validates network targets (IP addresses or domain names), retrieves key information about the IP, scans a range of TCP ports, displays open ports, and handles interruptions gracefully.

## 🚀 Features

- **Hostname Resolution**: Automatically resolves domain names (e.g., `google.com`) into IPv4 addresses.
- **IP Address Validation**: Uses Python's built-in `ipaddress` library to validate target IPs and handle error exceptions gracefully.
- **Network Metadata Info**: Displays target IP version and whether the address belongs to a public or private network range.
- **Port Range Scanning**: Loops through a specified range of ports (from 1 to 65535) using socket connections with connection timeouts to avoid hanging.
- **Keyboard Interrupt Handling**: Gracefully handles manual cancellation (`Ctrl+C`) and displays partial results.
- **Scan Summary**: Displays the list of discovered open ports and the total elapsed time of the scan.

## 🛠️ Usage

Run the script from your terminal:

```bash
python main.py
```

### Example Walkthrough

```text
Host Name : anaconda
Local IP  : 192.168.197.1
Enter Target IP Address or a domain name: scanme.nmap.org
Domain Name : scanme.nmap.org
IP Address  : 45.33.32.156
IP Address : 45.33.32.156
IP address version( v4 or v6):  4
Status :  PUBLIC
Enter start Port Number: 20
Enter end Port Number: 80
Start Port : 20
End Port : 80
start_time: 1785923849.1234
Port 22 is OPEN
Port 80 is OPEN
end_time: 1785923910.5678
Open Ports: [22, 80]
Total Time: 61.4444 seconds
```

## ⚙️ Architecture

The code is organized cleanly into modular functions:
- `local_device_info()`: Obtains the local machine's hostname and network interface IP.
- `resolve_domain(domain)`: Performs DNS resolution.
- `validate_ip(ip)`: Verifies if a string is a valid IP format.
- `display_ip_info(ip)`: Extracts network metadata via `ipaddress`.
- `get_port_range()`: Prompts for, validates, and returns start and end port boundaries.
- `check_port(ip, port)`: Connects using `socket.connect_ex()` with a 1-second timeout.
- `main()`: Manages execution flow, tracks elapsed time, and handles exceptions / user interruptions.
