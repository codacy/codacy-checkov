Logging SQL statements may include sensitive information that should not be recorded in logs.
This recommendation is applicable to PostgreSQL database instances.
The *log_min_duration_statement* database flag defines the minimum amount of execution time in milliseconds of a statement where the total duration of the statement is logged.
We recommend you ensure the *log_min_duration_statement* database flag for Cloud SQL PostgreSQL instances is disabled.
To achieve this, set the value to *-1*.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
