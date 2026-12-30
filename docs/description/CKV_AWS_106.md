This policy identifies AWS regions in which new EBS volumes are getting created without any encryption.
Encrypting data at rest reduces unintentional exposure of data stored in EBS volumes.
It is recommended to configure EBS volume at the regional level so that every new EBS volume created in that region will be enabled with encryption by using a provided encryption key.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
