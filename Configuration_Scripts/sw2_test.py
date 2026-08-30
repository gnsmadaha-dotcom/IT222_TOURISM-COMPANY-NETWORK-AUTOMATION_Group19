from device_details import device
from automation_common import execute
execute("SW2", device("SW2"), ["show mac address-table dynamic"], "test")
