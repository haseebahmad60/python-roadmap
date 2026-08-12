# Week 5: Networking and Security Exercises

This week contains small educational tools for learning how Python interacts with DNS, IP addresses, TCP sockets, hashes, salts, and password rules.

## Projects

| Project | Focus |
| --- | --- |
| `validate_domain` | Local host information, IPv4 lookup, and `socket.gaierror` handling |
| `DNS_lookup` | IPv4, IPv6, and canonical-name resolution with the standard library |
| `port_scanner` | Target validation and sequential TCP connection checks |
| `password_hasher` | Random salts, byte encoding, SHA-256, and the limits of fast hashes |
| `password_strength_checker` | Length and character-class checks with user feedback |

## Responsible use

The networking tools are learning exercises, not stealth or exploitation tools. Only scan hosts and networks you own or have explicit permission to test. A port being open does not by itself indicate a vulnerability.

The password examples are also educational. The SHA-256 exercise is not suitable for storing real user passwords; production systems should use a dedicated password-hashing function such as Argon2id, scrypt, or bcrypt through a maintained library.

## Concepts practiced

- DNS resolution and common lookup failures
- IPv4 and IPv6 validation with `ipaddress`
- TCP sockets, timeouts, and `connect_ex`
- Cryptographically secure random bytes with `secrets`
- Encoding binary salts for display
- Explaining security limitations instead of overstating guarantees

## Limitations

- The port scanner is sequential and can be slow across large ranges.
- DNS results depend on the operating system's configured resolver.
- The password-strength checker uses simple rules rather than breach data or entropy estimation.
- None of these exercises replaces established security tooling.
