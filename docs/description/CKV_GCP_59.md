A contained database includes all database settings and metadata required to define the database.
It has no configuration dependencies on the instance of the Database Engine where the database is installed.
Users can connect to the database without authenticating a login at the Database Engine level.
Isolating the database from the Database Engine makes it possible to easily move the database to another instance of SQL Server.
Contained databases have some unique threats that should be understood and mitigated by SQL Server Database Engine administrators.
Most of the threats are related to the USER WITH PASSWORD authentication process, which moves the authentication boundary from the Database Engine level to the database level,
We recommend you ensure the *contained database authentication* database flag for SQL Server database instances is disabled.
To achieve this, set the value to *Off*.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
