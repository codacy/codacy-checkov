SQL Server includes a firewall to block access to unauthorized connections.
More granular IP addresses can be defined by referencing the range of addresses available from specific datacenters.
The SQL server default Firewall exists with StartIp of 0.0.0.0 and EndIP of 0.0.0.0, allowing access to all Azure services.
A custom rule can be set with StartIp of 0.0.0.0 and EndIP of 255.255.255.255, allowing access from *any* IP over the Internet.
To reduce the potential attack surface for a SQL server, firewall rules should be defined with more granular IP addresses.
This is achieved by referencing the range of addresses available from specific datacenters.
We recommend SQL Databases do not allow ingress from 0.0.0.0/0, that is, any IP.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
