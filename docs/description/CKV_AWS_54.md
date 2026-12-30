Amazon S3 Block Public Access policy works at the account level and on individual buckets, including those created in the future.
It provides the ability to block existing public access, whether specified by an ACL or a policy, and ensures public access is not granted to newly created items.
If an AWS account is used to host a data lake or another business application, blocking public access will serve as an account-level guard against accidental public exposure.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
