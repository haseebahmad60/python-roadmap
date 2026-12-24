import socket
import ipaddress
import time

def local_device_info():
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    print(f"Host Name : {hostname}")
    print(f"Local IP  : {local_ip}")

def resolve_domain(domain):
    try:
        # socket.gethostbyname resolves a domain name (like google.com) to an IPv4 string.
        # This will raise socket.gaierror (Address-related error) if the domain does not exist.
        domain_name=socket.gethostbyname(domain)
        print(f"Domain Name : {domain}")
        print(f"IP Address  : {domain_name}")
        return domain_name
    except socket.gaierror:
        print(f"Error: Could not resolve '{domain}'. Invalid domain or check your connection.")
        return None




def validate_ip(ip):
    try:
        # ipaddress.ip_address raises a ValueError if the input string is not a valid IPv4 or IPv6 format.
        ip_obj=ipaddress.ip_address(ip)
        print(f"IP Address : {ip}")
        return True
    except ValueError:
        print(f"Error: '{ip}' is not a valid IP address.")
        return False


def get_target():
    ip_address=input("Enter Target IP Address or a domain name: ")
    if not ip_address:
        print("Error: IP Address cannot be empty.")
        return None
    
    # First check if the input is already a valid IP address.
    if validate_ip(ip_address):
        return ip_address
    else:
        # If it's not a valid IP, assume it's a domain name and try resolving it.
        resolved=resolve_domain(ip_address)
        return resolved
    
def display_ip_info(ip):
    try:
        # Creating an IP address object allows us to access built-in IP metadata features.
        ip_obj=ipaddress.ip_address(ip)
        print(f"IP Address : {ip}")
        print(f"IP addrees version( v4 or v6):  {ip_obj.version}")
        # is_private checks if the IP belongs to a private network block (e.g. 192.168.x.x, 10.x.x.x).
        print(f"Status :  {'PRIVATE' if ip_obj.is_private else 'PUBLIC'}")
       
        
    except ValueError:
        print(f"Error: '{ip}' is not a valid IP address.")

def get_port_range():
    start_port=input("Enter start Port Number: ").strip()
    end_port=input("Enter end Port Number: ").strip()
    if not start_port or not end_port:
        print("Error: Port cannot be empty.")
        return None
    try:
        start_port_obj=int(start_port)
        end_port_obj=int(end_port)
        # Port ranges are defined by 16-bit integers, from 1 to 65535.
        if start_port_obj<1 or start_port_obj>65535:
            print("Error: start Port must be between 1 and 65535.")
            return None
        if end_port_obj<1 or end_port_obj>65535:
            print("Error: end Port must be between 1 and 65535.")
            return None
        if start_port_obj>end_port_obj:
            print("Error: Start port must be less than end port.")
            return None
        print(f"Start Port : {start_port_obj}")
        print(f"End Port : {end_port_obj}")
        return start_port_obj,end_port_obj
    except ValueError:
        print("Error: Please write valid numbers for ports between 1 to 65535!")
        return  None

def check_port(ip,port):
    # socket.AF_INET specifies IPv4, socket.SOCK_STREAM specifies TCP protocol.
    socket_obj=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    # Set a 1-second timeout so the connection attempt doesn't hang indefinitely.
    socket_obj.settimeout(1)
    try:
       # connect_ex is preferred for scanners. It returns an error indicator (integer)
       # instead of raising a socket exception. 0 indicates the handshake succeeded (Open).
       result=socket_obj.connect_ex((ip,port))
       if result == 0:
            print(f"Port {port} is OPEN")
            return True
       else:
            print(f"Port {port} is CLOSED")
            return False
    except socket.error as e:
        print(f"Error: {e}")
        return False
    finally:
        # Finally block guarantees that the socket descriptor is closed and resource is freed.
        socket_obj.close()


def main():
    open_ports=[]
    local_device_info()
    target=get_target()
    if not target:
        return
    display_ip_info(target)
    ports=get_port_range()
    if not ports:
        return
    start_port,end_port=ports

    start_time=time.time()
    print(f"start_time: {start_time}")
    try:
        for port in range(start_port,end_port+1):
           if check_port(target,port):
            open_ports.append(port)
    except KeyboardInterrupt as e:
        print("\n[!] Scan stopped by user (Ctrl+C). Showing partial results...")
    except BaseException as e:
        print(f"Error: {e}")
    end_time=time.time()
    total_time=end_time-start_time
    print(f"end_time: {end_time}")
    print(f"Open Ports: {open_ports}")
    print(f"Total Time: {total_time} seconds")
      
if __name__=="__main__":
    main()