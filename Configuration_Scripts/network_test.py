"""Integrated operational tests for Reservations and Management across both tourism offices."""
from device_details import device
from automation_common import execute
tests = {
     "R1": ["ping 10.19.19.2", "ping 192.168.44.10 source 192.168.34.1", "ping 192.168.134.10", "ping 192.168.144.10", "traceroute 192.168.134.10"],
 "R2": ["ping 192.168.34.10", "ping 192.168.44.10", "traceroute 192.168.44.10"],
}

for name, commands in tests.items(): execute(name, device(name), commands, "test")
