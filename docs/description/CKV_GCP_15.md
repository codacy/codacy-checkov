Dataset-level permissions help determine which users, groups, and service accounts are allowed to access tables, views, and table data in a specific BigQuery dataset.
You can configure BigQuery permissions at a higher level in the Cloud IAM resource hierarchy.
Your configurations are inherited and based on the IAM structure you select to apply.
We recommend you ensure private datasets remain private by avoiding the *All Authenticated Users* option which  gives all Google account holders access to the dataset, and makes the dataset public.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
