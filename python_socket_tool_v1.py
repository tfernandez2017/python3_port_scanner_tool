import socket
import termcolor

# importing the socket library to have my machine be able
# to communicate with other machines using TCP & UDP protocols

# Set up for loop based on number of ports User enters for an IP address
def scan(target, ports):
    print(termcolor.colored('\n ' + ' Starting Scan for ' + str(target), 'cyan'))
    for port in range(1, ports):
        scan_port(target, port)

# Create a socket connection, take an IP Address and a Port
# Number from the User, if port is opened, print open, if port
#  is closed, print closed
def scan_port(ipaddress, port):
    try:
        my_walkie_talkie = socket.socket()
        my_walkie_talkie.connect((ipaddress, port))
        print("[+] Port Opened " + str(port))
        my_walkie_talkie.close()
    except:
        pass

# Banner function to add Banner Grabbing feature
def banner_grabber(ip, port):
      try:
        #   Initialize a socket and connect to the given IP and port
        my_walkie_talkie = socket.socket()
        my_walkie_talkie.settimeout(5)
        my_walkie_talkie.connect((ip, int(port)))

#         Receive Banner and Decode to a string
        banner = my_walkie_talkie.recv(1024).decode().strip()
        print(f"Banner for {ip}:{port} -> {banner}")
      except socket.error as e:
          print(f"Error: {e}")
      finally:
          # Ensure socket is closed after the operation
          my_walkie_talkie.close()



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
        scan(ipaddr.strip(' '), ports)
else:
    scan(targets, ports)
    banner_grabber(targets, ports)







