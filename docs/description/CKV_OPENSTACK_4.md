When managing a compute instance in Terraform, you can override the root password using admin_pass.
However, this is stored in plaintext and therefore exposes the root password to credential theft.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
