# 🔍 DNS Lookup Tool

A simple and interactive cybersecurity utility built in Python to resolve DNS records (A, AAAA, and CNAME) for a target domain using only the built-in standard library (`socket`).

---

## 📖 How it Works

The tool uses Python's built-in `socket.getaddrinfo()` method to query your system's configured DNS servers for three essential record types:

1. **A Records (IPv4):** Maps a hostname/domain name to an IPv4 address.
2. **AAAA Records (IPv6):** Maps a hostname/domain name to an IPv6 address.
3. **CNAME Records (Canonical Name):** Maps one domain name (an alias) to another domain name (the canonical name).

---

## 🚀 How to Run

No external dependencies are required. Simply run:

```bash
python main.py
```

### Example Usage & Output

```text
=============================================
      🛡️  PYTHON DNS LOOKUP TOOL 🛡️      
=============================================
Options:
1. Perform DNS Lookup
2. Quit
Select an option (1-2): 1
Enter domain name (e.g., google.com): github.com

Resolving records for github.com...

=============================================
 🔍 DNS LOOKUP RESULTS FOR: GITHUB.COM
=============================================
🌐 A Records (IPv4 Addresses):
   ├─ 140.82.121.4
🌐 AAAA Records (IPv6 Addresses):
   ├─ 2001:4860:4860::8888 (if configured)
=============================================
```
