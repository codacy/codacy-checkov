RDS does not log attempted connections by default.
Enabling the log_connections setting creates log entries for each attempted connection to the server, along with the successful completion of client authentication.
This information can be useful in troubleshooting issues and determining any unusual connection attempts to the server.
We recommend you set the log_connections database flag for Alibaba Cloud RDS instances to on.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
