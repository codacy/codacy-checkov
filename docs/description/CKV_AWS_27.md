Amazon Simple Queue Service (SQS) provides the ability to encrypt queues so sensitive data is passed securely.
It uses server-side-encrypyion (SSE) and supports AWS-managed Customer Master Key (CMK), as well as self-created/self-managed keys.
SSE encrypts only the body of the message, with queue metadata and message metadata out of scope, and backlogged messages not encrypted.
If you operate in a regulated market, such as HIPAA for healthcare, PCI DSS for finance, or FedRAMP for government, you need to ensure sensitive data messages passed in this service are encrypted at rest.
We recommend you encrypt Data Queued using SQS.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
