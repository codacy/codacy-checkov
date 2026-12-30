The IgnorePublicAcls setting causes S3 to ignore all public ACLs on a bucket and any objects that it contains.
Enabling this setting does not affect the persistence of any existing ACLs and does not prevent new public ACLs from being set.
This setting will block public access granted by ACLs while still allowing PUT Object calls that include a public ACL.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
