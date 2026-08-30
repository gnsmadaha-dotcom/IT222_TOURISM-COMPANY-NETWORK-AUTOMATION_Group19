"""Configure Site A router-on-a-stick and static routes for Tourism Company R1."""
from device_details import device
from automation_common import execute
commands = [
    "hostname R1", "interface GigabitEthernet0/0", "no ip address", "no shutdown",
    "interface GigabitEthernet0/0.34", "encapsulation dot1Q 34", "ip address 192.168.34.1 255.255.255.0",
    "interface GigabitEthernet0/0.44", "encapsulation dot1Q 44", "ip address 192.168.44.1 255.255.255.0",
    "interface GigabitEthernet0/1", "ip address 10.19.19.1 255.255.255.252", "no shutdown",
    "ip route 192.168.134.0 255.255.255.0 10.19.19.2", "ip route 192.168.144.0 255.255.255.0 10.19.19.2",
]
execute("R1", device("R1"), commands, "config", save=True)
