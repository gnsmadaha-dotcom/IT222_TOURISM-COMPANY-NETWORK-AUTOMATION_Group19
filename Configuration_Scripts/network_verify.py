"""Integrated verification: check router-on-a-stick/static routes and switch VLAN/trunks."""
from device_details import device
from automation_common import execute
checks = {
 "R1": ["show ip interface brief", "show ip route static"],
 "R2": ["show ip interface brief", "show ip route static"],
 "SW1": ["show vlan brief", "show interfaces trunk"],
 "SW2": ["show vlan brief", "show interfaces trunk"],
}
for name, commands in checks.items(): execute(name, device(name), commands, "verification")
