"""Configure Tourism Company Site B switching, VLANs, access ports, and trunk."""
from device_details import device
from automation_common import execute
commands = [
    "hostname SW2", "vlan 34", "name Reservations", "vlan 44", "name Management",
    "interface GigabitEthernet0/1", "switchport mode access", "switchport access vlan 34","spanning-tree portfast", "no shutdown",
    "interface GigabitEthernet0/2", "switchport mode access", "switchport access vlan 44", "spanning-tree portfast", "no shutdown",
    "interface GigabitEthernet0/3", "switchport mode truck", "switchport truck allowed  vlan 34,44",  "no shutdown",
]
execute("SW2", device("SW2"), commands, "config", save=True)

   