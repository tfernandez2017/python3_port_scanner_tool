import socket
import termcolor

# importing the socket library to have my machine be able
# to communicate with other machines using TCP & UDP protocols

# Set up for loop based on number of ports User enters for an IP address
def scan(target, ports):
    print(termcolor.colored('\n ' + ' Starting Scan for ' + str(target), 'cyan'))
    for port in range(1, ports + 1):
        scan_port(target, port)

# Create a socket connection, take an IP Address and a Port
# Number from the User, if port is opened, print open, if port
#  is closed, print closed
def scan_port(ipaddress, port):
    try:
        my_walkie_talkie = socket.socket()
        my_walkie_talkie.settimeout(1.5) # Prevents hanging on filtered ports
        my_walkie_talkie.connect((ipaddress, port))

        # Try banner grabbing with already connected socket
        try:
            banner = my_walkie_talkie.recv(1024).decode('utf-8', errors='ignore').strip()
            if banner:
                print(termcolor.colored(f"[+] Port {port} Open -> Banner: {banner}", 'green'))
            else:
                print(termcolor.colored(f"[+] Port {port} Open (No Banner)", 'green'))
        except socket.timeout:
            print(termcolor.colored(f"[+] Port {port} Open (Service didn't send a banner first)", 'green'))

        my_walkie_talkie.close()
    except (socket.timeout, ConnectionRefusedError, OSError):
        # Port is Closed/unreachable
        pass



# targets will contain user's input (IP address(s))
# ports will contain user's input (how many port numbers)
targets = input(" [*] Enter Targets to Scan (split them by ,): ")
ports = int(input(" [*] Enter Number of Ports to Scan: "))

# If user's input contains multiple IP addresses meaning,
# if the input contains a comma (,) in the string "targets"
# Print "Scanning multiple targets" and
# then split that string by the comma (turning it into a list),
# then run the scan function above

if ',' in targets:
    print(termcolor.colored((" [*] Scanning Multiple Targets"), 'green'))
    for ipaddr in targets.split(','):
        scan(ipaddr.strip(), ports)
else:
    scan(targets.strip(), ports)








