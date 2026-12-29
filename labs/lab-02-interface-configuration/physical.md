# Lab port worksheet

Use this sheet for labs 02 through 05. Do not commit it if you fill in a real address.

| Item | Your value |
| --- | --- |
| SR OS release | |
| r1 lab port | SR-SIM: `1/1/c1/1`. Hardware: from `show port` |
| r2 lab port | |
| Port name contains `c` | yes on the SR-SIM topology |
| r1 link address | 192.0.2.0/31 |
| r2 link address | 192.0.2.1/31 |

On SR-SIM, `1/1/c1/1` is slot 1, MDA 1, connector 1, breakout port 1. If the hardware port has no `c`, skip the connector breakout in the lesson and bind the router interface to the port you wrote here.
