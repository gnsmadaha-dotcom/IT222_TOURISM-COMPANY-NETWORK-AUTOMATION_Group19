"""Set the current GNS3 server address, console ports, and optional IOS credentials."""
GNS3_HOST = "192.168.93.128"
USERNAME = ""
PASSWORD = ""
SECRET = ""

TELNET_PORTS = {"R1": 5006, "R2": 5009, "SW1": 5007, "SW2": 5010}

def device(name):
    return {"device_type": "cisco_ios_telnet", "host": GNS3_HOST,
            "username": USERNAME, "password": PASSWORD, "secret": SECRET,
            "port": TELNET_PORTS[name]}
