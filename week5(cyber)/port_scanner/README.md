# TCP Port Scanner

An educational command-line scanner that resolves a hostname or accepts an IP address, validates a TCP port range, and checks each port with a timed socket connection.

## Responsible use

Only scan systems and networks you own or have explicit permission to test. This project is intended to explain TCP connection checks and error handling, not to provide stealth, evasion, or exploitation features.

## Features

- Accepts an IPv4 address or resolvable hostname
- Validates addresses with `ipaddress`
- Validates port bounds from 1 to 65535
- Uses `socket.connect_ex` with a one-second timeout
- Records open ports and elapsed scan time
- Handles `Ctrl+C` and prints partial results

## Usage

```powershell
python main.py
```

The program prompts for a target and an inclusive start/end port range. For a safe local test, use `127.0.0.1` and a small range containing a service you started yourself.

## Concepts demonstrated

- DNS resolution with `socket.gethostbyname`
- IP metadata with `ipaddress.ip_address`
- TCP sockets and connection return codes
- Timeouts, cleanup in `finally`, and interruption handling
- Measuring elapsed time

## Limitations

- The scanner is IPv4-oriented because it creates an `AF_INET` socket.
- Ports are checked sequentially, so large ranges can be slow.
- Closed, filtered, and timed-out ports are not distinguished in the final summary.
- Service detection, UDP scanning, concurrency, and result export are outside this learning exercise.
