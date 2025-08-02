🧾 Description

This Python script gathers and displays key network information about the system it's run on. It retrieves:

    The system's hostname and primary IP address

    All available network interfaces, along with:

        Their IPv4 addresses

        Subnet masks

    The system's default gateway

It uses the socket and netifaces libraries.
🔧 Dependencies

    Python 3.x

    netifaces library

To install netifaces, run:

pip install netifaces

🧠 How It Works (Line-by-Line Explanation)
1. Import Required Libraries

import netifaces
import socket

    socket: Provides access to hostname and IP functions.

    netifaces: Allows access to network interface details.

2. Get Hostname and Primary IP

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print('Host name is : {}'.format(hostname))

    gethostname() retrieves the local system’s hostname.

    gethostbyname() gets the corresponding IP address.

    Prints the hostname to the console.

3. Get Network Interface Information

iface = netifaces.interfaces()

    Lists all network interfaces (e.g., eth0, lo, wlan0).

for i in iface:
    ipaddress = netifaces.ifaddresses(i)

    Iterates over each interface and gets its assigned addresses.

    if netifaces.AF_INET in ipaddress:
        ipadd = ipaddress[netifaces.AF_INET][0]
        print("network interface : {}".format(i))
        print("\n address : {}".format(ipadd["addr"]))
        print("\n netmask : {}".format(ipadd["netmask"]))

    If the interface has an IPv4 (AF_INET) address, it:

        Prints the interface name

        Shows the IPv4 address

        Displays the subnet mask

4. Get Default Gateway

gateways = netifaces.gateways()

    Gets all known gateways for the system.

if 'default' in gateways and netifaces.AF_INET in gateways['default']:
    print("default gateway: {}".format(gateways['default'][netifaces.AF_INET][0]))
else:
    print("default gateway: Not found")

    Checks whether a default gateway for IPv4 exists.

    If found, prints it. Otherwise, prints "Not found".

🧪 Example Output

Host name is : my-computer
network interface : lo
 address : 127.0.0.1
 netmask : 255.0.0.0

network interface : wlan0
 address : 192.168.1.10
 netmask : 255.255.255.0

default gateway: 192.168.1.1

📂 Use Cases

    System/network diagnostics

    Security testing tools (information gathering)

    Automation scripts for network configuration verification
