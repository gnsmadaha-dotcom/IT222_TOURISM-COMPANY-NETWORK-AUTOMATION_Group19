"""Configure Site B router-on-a-stick and static routes for Tourism Company R2."""
from device_details import device
from automation_common import execute
commands = [
    "hostname R2", "interface GigabitEthernet0/0", "no ip address", "no shutdown",
    "interface GigabitEthernet0/0.34", "encapsulation dot1Q 34", "ip address 192.168.134.1 255.255.255.0",
    "interface GigabitEthernet0/0.44", "encapsulation dot1Q 44", "ip address 192.168.144.1 255.255.255.0",
    "interface GigabitEthernet0/1", "ip address 10.19.19.2 255.255.255.252", "no shutdown",
    "ip route 192.168.34.0 255.255.255.0 10.19.19.1", "ip route 192.168.44.0 255.255.255.0 10.19.19.1",
]
execute("R2", device("R2"), commands, "config", save=True)
