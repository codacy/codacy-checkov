This check ensures that you have enabled query logging set up for your PostgreSQL database instance.
An instance needs to have a non-default parameter group and two parameters set - that of _log_statement_ and _log_min_duration_statement_, these need to be set to _all_ and _1_ respectively to get sufficient logs.
_Note_ Setting querying logging can expose secrets (including passwords) from your queries, - restrict and encrypt to mitigate.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
