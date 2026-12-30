PostgreSQL does not log attempted connections by default.
Enabling the *log_connections* setting creates log entries for each attempted connection to the server, along with successful completion of client authentication.
This information can be useful in troubleshooting issues and to determine any unusual connection attempts to the server.
We recommend you set the *log_connections* database flag for Cloud SQL PostgreSQL instances to *on*.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
