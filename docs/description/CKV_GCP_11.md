Cloud SQL is a fully managed relational database service for MySQL, PostgreSQL, and SQL Server.
It offers data encryption at rest and in transit, Private connectivity with VPC and user-controlled network access with firewall protection.
It is possible to configure Cloud SQL to have a public IPv4 address.
This means your cluster can accept connections from specific IP addresses, or a range of addresses, by adding authorized addresses to your instance.
We do not recommend this option.
We recommend you ensure Cloud SQL Database Instances are not publicly accessible, to help secure against attackers scanning the internet in search of public databases.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
