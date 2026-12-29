# Lab 09 port worksheet

Use this sheet for labs 09 and 10. Do not commit it if you fill in a real address.

| Item | Your value |
| --- | --- |
| SR OS release | |
| r1 lab port | SR-SIM: `1/1/c1/1`. Hardware: from `show port` |
| r2 lab port | |
| Port name contains `c` | yes on the SR-SIM topology |
| r1 system address | 192.0.2.10/32 |
| r2 system address | 192.0.2.20/32 |
| Static RP | 192.0.2.10 |
| Group | 233.252.0.1/32 |

If the hardware port has no `c`, skip the connector breakout and bind `to-peer` to the port you wrote here. Leave the link encapsulation unset.
