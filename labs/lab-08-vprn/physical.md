# Lab 08 port worksheet

Use this sheet for lab 08. Do not commit it if you fill in a real address.

| Item | Your value |
| --- | --- |
| SR OS release | |
| r1 lab port | SR-SIM: `1/1/c1/1`. Hardware: from `show port` |
| r2 lab port | |
| Port name contains `c` | yes on the SR-SIM topology |
| r1 system address | 192.0.2.10/32 |
| r2 system address | 192.0.2.20/32 |
| VPRN name | `VPRN1` |
| route target | `target:65000:1` |
| r1 loopback in the VPRN | 198.51.100.1/32 |
| r2 loopback in the VPRN | 198.51.100.2/32 |

If the hardware port has no `c`, skip the connector breakout in the lesson and bind `to-peer` to the port you wrote here. The /31 stays untagged. The VPRN loopback is not a SAP.
