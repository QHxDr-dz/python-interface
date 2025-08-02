import netifaces
import socket

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print('Host name is : {}'.format(hostname))

iface = netifaces.interfaces()
for i in iface:
    ipaddress = netifaces.ifaddresses(i)
    if netifaces.AF_INET in ipaddress:
        ipadd = ipaddress[netifaces.AF_INET][0]
        print("network interface : {}".format(i))
        print("\n address : {}".format(ipadd["addr"]))
        print("\n netmask : {}".format(ipadd["netmask"]))

gateways = netifaces.gateways()
if 'default' in gateways and netifaces.AF_INET in gateways['default']:
    print("default gateway: {}".format(gateways['default'][netifaces.AF_INET][0]))
else:
    print("default gateway: Not found")

