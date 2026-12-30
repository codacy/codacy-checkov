Enabling the *log_disconnections* database flag logs the end of each session, including the session duration.
PostgreSQL does not log session details by default, including duration and session end details.
Enabling the *log_disconnections* database flag creates log entries at the end of each session, useful when troubleshooting issues and determining unusual activity across a time period.
The *log_disconnections* and *log_connections* work hand in hand and usually the pair would be enabled/disabled together.
We recommended you set the *log_disconnections* flag for a PostgreSQL instance to *On*.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
