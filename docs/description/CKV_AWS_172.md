Amazon Quantum Ledger Database (Amazon QLDB) is a fully managed ledger database for cryptographically verifiable transaction logging.
You can use the QLDB API or the AWS Command Line Interface (AWS CLI) to create, update, and delete ledgers in Amazon QLDB.
You can also list all the ledgers in your account, or get information about a specific ledger.
Deletion protection is enabled by default.
To successfully delete this resource via Terraform, deletion_protection = false must be applied before attempting deletion.
In CloudFormation the flag that prevents a ledger from being deleted by any user.
If not provided on ledger creation, this feature is enabled (true) by default.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
