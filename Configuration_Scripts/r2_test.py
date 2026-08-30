from device_details import device
from automation_common import execute
execute("R2", device("R2"), ["ping 10.19.19.1", "ping 192.168.144.10 source 192.168.134.1", "ping 192.168.34.10", "ping 192.168.44.10", "traceroute 192.168.34.10"], "test")
