import socket

def display_local_host_info():
    """
    Retrieves and displays the local computer's name (hostname)
    and its local IP address.
    """
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        
        print("\n=== 🖥️  Local System Information ===")
        print(f"Host Name : {hostname}")
        print(f"Local IP  : {local_ip}")
        print("===================================\n")
    except socket.error as e:
        print(f"Error retrieving local host info: {e}")

def resolve_domain(domain_name):
    """
    Resolves a domain name (like google.com) to an IP address using DNS.
    """
    try:
        ip_address = socket.gethostbyname(domain_name)
        print(f"\n✅ Resolved successfully!")
        print(f"Website : {domain_name}")
        print(f"IP      : {ip_address}\n")
    except socket.gaierror:
        # gaierror: Get Address Info Error (usually invalid domain or offline)
        print(f"\n❌ Error: Could not resolve '{domain_name}'. Invalid domain or check your connection.\n")

def main():
    print("=" * 40)
    print("      🌐 NETWORKING EXPLORER 🌐      ")
    print("=" * 40)
    
    # Step 1 & 2: Show local network info
    display_local_host_info()
    
    # Step 3, 4, 5 & 6: Domain resolution loop
    while True:
        print("Options:")
        print("1. Resolve a domain/website")
        print("2. Quit")
        choice = input("Select an option (1-2): ").strip()
        
        if choice == "1":
            domain = input("Enter website (e.g., google.com): ").strip()
            if not domain:
                print("⚠️ Please enter a valid website name.")
                continue
            resolve_domain(domain)
        elif choice == "2" or choice.lower() == 'q':
            print("\n👋 Thank you for using Networking Explorer! Keep learning.")
            break
        else:
            print("⚠️ Invalid choice. Please select 1 or 2.")
            print("-" * 40)

if __name__ == "__main__":
    main()