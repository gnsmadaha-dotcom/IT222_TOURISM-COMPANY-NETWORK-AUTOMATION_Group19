from device_details import device
from automation_common import execute
execute("R2", device("R2"), ["show ip interface brief", "show interfaces GigabitEthernet0/0.34", "show interfaces GigabitEthernet0/0.44", "show ip route static", "show running-config | include ^ip route"], "verification")
