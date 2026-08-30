from device_details import device
from automation_common import execute
execute("SW1", device("SW1"), ["show vlan brief", "show interfaces trunk", "show interfaces status", "show mac address-table dynamic"], "verification")
