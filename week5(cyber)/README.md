# 🌐 Python Networking Explorer

A simple command-line utility built as part of the **Python Roadmap — Week 5 (Cybersecurity)**. This tool explores basic networking operations in Python, such as retrieving hostname information, identifying local IP addresses, and performing DNS lookup resolution on target domains.

## 🧠 Concepts Learned

### 1. Hostnames & Local IPs
Every computer on a network has a **hostname** (a human-readable name) and an **IP address** (a logical address like `192.168.x.x` or `10.x.x.x` that indicates where it is on the local network).
- **Python implementation**: 
  - `socket.gethostname()` retrieves your system's hostname.
  - `socket.gethostbyname(hostname)` converts that hostname into the matching IP address.

### 2. DNS (Domain Name System)
Computers communicate using IP addresses, but humans prefer domain names like `google.com`. DNS acts as the phonebook of the internet, resolving domain names into public IP addresses.
- **Python implementation**: `socket.gethostbyname("google.com")` queries the configured DNS server to retrieve the IP address.

### 3. Error Handling (`socket.gaierror`)
If a domain does not exist, or the system is offline, looking up a name raises a `socket.gaierror` (Get Address Info error). We catch this to prevent program crashes.

---

## 🛠️ How to Use

1. Run the script:
   ```bash
   python main.py
   ```
2. The program will display your local hostname and IP address.
3. Choose option `1` to resolve a domain, then enter a website name (e.g., `google.com` or `github.com`).
4. Choose option `2` or enter `q` to quit the program.
