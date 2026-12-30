The Azure platform allows a SQL server to be created as a service.
Auditing tracks database events and writes them to an audit log in the Azure storage account.
It also helps to maintain regulatory compliance, understand database activity, and gain insight into discrepancies and anomalies that could indicate business concerns or suspected security violations.
We recommend you enable auditing at the server level, ensuring all existing and newly created databases on the SQL server instance are audited.

NOTE: An auditing policy applied to a SQL database does not override an auditing policy or settings applied on the SQL server where the database is hosted.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
