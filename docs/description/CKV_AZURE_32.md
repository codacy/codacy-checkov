Enabling *connection_throttling* allows the PostgreSQL Database to set the verbosity of logged messages.
It generates query and error logs with respect to concurrent connections that could lead to a successful Denial of Service (DoS) attack by exhausting connection resources.
A system can also fail or be degraded by an overload of legitimate users.
Query and error logs can be used to identify, troubleshoot, repair configuration errors, and address sub-optimal performance issues.
We recommend you set *connection_throttling* to *On* for PostgreSQL Server Databases.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
