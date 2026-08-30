# IT 222 - Assignment 19: Tourism Company Network

**Course:** IT 222  
**Assignment:** 19  
**Scenario:** Tourism Company Network  
**Group number:** 19  
**Group members:** Agnes Joshua Madaha 2024/0115, Mgesi Jeremia Zacharia 2024/0650, Mulokozi 2024/0553, Ishekeli Goodluck 2024/0272

## 1. Scenario and design

The tourism company has two offices. Reservation agents need reliable access to reservation systems at either office; Management staff likewise need access to management resources at either office. The two functions are kept in distinct VLANs to maintain logical separation. Each office uses router-on-a-stick for local inter-VLAN routing. R1 and R2 are joined by a routed point-to-point link and use **static routing only**, as required by Assignment 19 (no OSPF is configured).

`Reservations-PC-A -- SW1 -- R1 ===== R2 -- SW2 -- Reservations-PC-B`  
`Management-PC-A   -- SW1 -- R1 ===== R2 -- SW2 -- Management-PC-B`

## 2. Addressing plan and documented assumptions

| Location / function | VLAN | Network | Router gateway | Test host |
|---|---:|---|---|---|
| Site A Reservations | 34 | 192.168.34.0/24 | R1 Gi0/0.34: 192.168.34.1 | 192.168.34.10/24 |
| Site A Management | 44 | 192.168.44.0/24 | R1 Gi0/0.44: 192.168.44.1 | 192.168.44.10/24 |
| Site B Reservations | 34 | 192.168.134.0/24 | R2 Gi0/0.34: 192.168.134.1 | 192.168.134.10/24 |
| Site B Management | 44 | 192.168.144.0/24 | R2 Gi0/0.44: 192.168.144.1 | 192.168.144.10/24 |
| R1-R2 routed link | - | 10.19.19.0/30 | R1 Gi0/1: 10.19.19.1 | R2 Gi0/1: 10.19.19.2 |

The guide specifies the VLANs, site networks, router link, and static routing, but not individual gateways, host addresses, or interface/port numbering. This submission therefore uses the conventional `.1` default gateway and `.10` test host values. It assumes `Gi0/0` is the router-to-switch trunk, `Gi0/1` is R1-R2, SW `Gi0/1` is the trunk, SW `Gi0/2` is Reservations, and SW `Gi0/3` is Management. Change only the interface/port identifiers if the actual GNS3 device image uses different names.

Static routes are R1 -> `192.168.134.0/24` and `192.168.144.0/24` via `10.19.19.2`; R2 -> `192.168.34.0/24` and `192.168.44.0/24` via `10.19.19.1`.

## 3. Scenario requirements analysis

| Requirement | Configuration | Verification evidence | Operational test |
|---|---|---|---|
| Separate tourism functions | VLAN 34 Reservations and VLAN 44 Management; access-port assignment | `show vlan brief`, `show interfaces status` | Confirm each VPCS is on its assigned port/VLAN |
| Carry both functions to their router | 802.1Q trunk allowing VLANs 34,44 | `show interfaces trunk` | Router subinterfaces are up/up |
| Local gateway service | R1/R2 `.34` and `.44` subinterfaces | `show ip interface brief` | Each VPCS pings its local `.1` gateway |
| Connect the two offices | 10.19.19.0/30 link plus static routes | `show ip route static` | R1/R2 ping each other; traceroute follows R1-R2 |
| Cross-office Reservations service | Routes to 192.168.34.0/24 and 192.168.134.0/24 | R1/R2 static-route entries | 192.168.34.10 -> 192.168.134.10 |
| Cross-office Management service | Routes to 192.168.44.0/24 and 192.168.144.0/24 | R1/R2 static-route entries | 192.168.44.10 -> 192.168.144.10 |

## 4. Folder contents

- `Configuration_Scripts/`: completed Assignment 19 scripts. `automation_common.py` deliberately retains the supplied Netmiko pattern: `ConnectHandler`, optional enable, timeout/authentication/general exception handling, and safe disconnect. `device_details.py` is the one place to enter the current GNS3 connection values.
- `Templates/`: unmodified supplied reusable templates.
- `Usage_Examples/`: supplied usage examples retained for reference; they are not the submitted scenario solution.
- `GNS3_Project_File/`: place the saved `.gns3` project and project files here before submission.

## 5. GNS3 and TELNET preparation

1. Build and cable R1-SW1, R1-R2, R2-SW2. Attach a VPCS or equivalent host to each SW `Gi0/2` and `Gi0/3` access port.
2. In each VPCS console enter: `ip 192.168.34.10/24 192.168.34.1`, `ip 192.168.44.10/24 192.168.44.1`, `ip 192.168.134.10/24 192.168.134.1`, or `ip 192.168.144.10/24 192.168.144.1` as appropriate.
3. Start all four IOS devices. In GNS3, open each device's console information and note the GNS3 server/VM IP and its current TELNET console port.
4. Edit `Configuration_Scripts/device_details.py`: replace `REPLACE_WITH_GNS3_VM_IP`, set `TELNET_PORTS` for R1/R2/SW1/SW2, and enter IOS credentials only when configured. Ports shown there (5000-5003) are examples, not guaranteed GNS3 values.
5. Install dependencies once: `python -m pip install -r requirements.txt`.

## 6. Script execution and evidence

Run from `Configuration_Scripts` in this exact order:

1. `python r1_config.py`, `python r2_config.py`, `python sw1_config.py`, `python sw2_config.py`
2. `python r1_verify.py`, `python r2_verify.py`, `python sw1_verify.py`, `python sw2_verify.py`
3. `python r1_test.py`, `python r2_test.py`, `python sw1_test.py`, `python sw2_test.py`
4. `python network_verify.py`
5. `python network_test.py`

Save terminal output or screenshots as evidence. Successful network verification shows VLANs 34/44, trunk VLANs 34/44, all router subinterfaces and the 10.19.19.0/30 link operational, and the two expected static routes on each router. Successful network testing shows router link reachability, both cross-office function tests, and traceroutes across R1-R2.

Also capture the required host-originated evidence in GNS3:

1. Reservations-PC-A: `ping 192.168.34.1`, then `ping 192.168.134.10`.
2. Management-PC-A: `ping 192.168.44.1`, then `ping 192.168.144.10`.
3. Reservations-PC-B: `ping 192.168.34.10`.
4. Management-PC-B: `ping 192.168.44.10`.

These prove local gateway operation and end-to-end Reservations and Management connectivity, respectively. The scripts do not falsely claim to configure host VPCS consoles; that is completed in GNS3 before automation runs.

s