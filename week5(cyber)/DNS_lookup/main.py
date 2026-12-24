import socket
import ipaddress
import sys


def validate_ip(ip):
    """
    Checks whether the given string is a valid IPv4 or IPv6 address.
    Returns an IP object if valid, otherwise None.
    """
    try:
        return ipaddress.ip_address(ip)
    except ValueError:
        return None


def resolve_target(domain):
    """
    Resolves a domain name to an IPv4 (A Record).
    Returns the IPv4 address or None.
    """
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return None


def resolve_cname(domain):
    """
    Attempts to obtain the canonical (official) hostname.

    Returns:
        Canonical hostname if available.
        Otherwise returns the original domain.
    """
    try:
        info = socket.getaddrinfo(
            domain,
            None,
            flags=socket.AI_CANONNAME
        )

        if info:
            cname = info[0][3]

            if cname:
                return cname

        return domain

    except socket.gaierror:
        return None


def resolve_ipv6(domain):
    """
    Retrieves IPv6 (AAAA) addresses.

    Returns a list of IPv6 addresses.
    """

    ipv6_addresses = []

    try:
        info = socket.getaddrinfo(
            domain,
            None,
            family=socket.AF_INET6
        )

        for item in info:
            ipv6 = item[4][0]

            if ipv6 not in ipv6_addresses:
                ipv6_addresses.append(ipv6)

    except socket.gaierror:
        pass

    return ipv6_addresses


def display_results(target, ipv4, cname, ipv6_addresses):
    """
    Displays all DNS lookup results.
    """

    print("\n" + "=" * 50)
    print("             DNS LOOKUP RESULTS")
    print("=" * 50)

    print(f"Target            : {target}")
    print(f"IPv4 Address      : {ipv4}")

    print(f"Canonical Name    : {cname}")

    print("\nIPv6 Addresses:")

    if ipv6_addresses:
        for address in ipv6_addresses:
            print(f"  {address}")
    else:
        print("  None Found")

    print("=" * 50)


def main():

    print("=" * 50)
    print("         PYTHON DNS LOOKUP TOOL")
    print("=" * 50)

    while True:

        try:

            target = input(
                "\nEnter domain/IP (Q to quit): "
            ).strip()

            if target.lower() == "q":
                print("Goodbye!")
                break

            ip = validate_ip(target)

            if ip:
                print("\nTarget is already an IP Address.")
                print(ip)
                continue

            ipv4 = resolve_target(target)

            if ipv4 is None:
                print("Unable to resolve that domain.")
                continue

            cname = resolve_cname(target)

            ipv6 = resolve_ipv6(target)

            display_results(
                target,
                ipv4,
                cname,
                ipv6
            )

        except KeyboardInterrupt:
            print("\n\nProgram interrupted.")
            sys.exit()

        except Exception as e:
            print(f"Unexpected Error: {e}")


if __name__ == "__main__":
    main()