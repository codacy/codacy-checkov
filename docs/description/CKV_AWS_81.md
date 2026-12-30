Amazon MSK integrates with AWS Key Management Service (KMS) for server-side encryption.
When you create an MSK cluster, you can specify the AWS KMS CMK for Amazon MSK to use to encrypt your data at rest.
If you don't specify a CMK, Amazon MSK creates an AWS managed CMK for you and uses it on your behalf.
We recommend using encryption in transit and at rest to secure your managed Kafka queue.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
