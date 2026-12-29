# Lab 07 port worksheet

Use this sheet for lab 07. Do not commit it if you fill in a real address.

| Item | Your value |
| --- | --- |
| SR OS release | |
| r1 access port toward ce1 | SR-SIM: `1/1/c1/1`. Hardware: from `show port` |
| r1 access port toward ce2 | SR-SIM: `1/1/c2/1`. Hardware: from `show port` |
| ce1 port | SR-SIM: `1/1/c1/1` |
| ce2 port | SR-SIM: `1/1/c1/1` |
| Port name contains `c` | yes on the SR-SIM topology |
| VLAN tag on each SAP | 1 |
| VPLS name | `VPLS1` |
| ce1 address | 198.51.100.1/24 |
| ce2 address | 198.51.100.2/24 |

If a hardware port has no `c`, skip the connector breakout in the lesson. The SAP id is that port, a colon, and tag `1`. ce2 uses its own port. It does not use r1's second connector.
