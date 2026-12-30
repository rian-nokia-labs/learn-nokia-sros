# Lab 11 port worksheet

Use this sheet for labs 11 and 12. Do not commit it if you fill in a real address.

| Item | Your value |
| --- | --- |
| SR OS release | |
| r1 lab port | SR-SIM: `1/1/c1/1`. Hardware: from `show port` |
| r2 lab port | |
| Port name contains `c` | yes on the SR-SIM topology |
| r1 system address | 192.0.2.10/32 |
| r2 system address | 192.0.2.20/32 |
| Area address | 49.0001 |

If the hardware port has no `c`, skip the connector breakout and bind `to-peer` to the port you wrote here. Leave the link encapsulation unset. Leave `system-id` unset.
