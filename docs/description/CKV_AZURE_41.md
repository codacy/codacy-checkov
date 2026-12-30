The Azure Key Vault (AKV) enables users to store and keep secrets within the Microsoft Azure environment.
Secrets in the AKV are octet sequences with a maximum size of 25k bytes each.
The exp (expiration time) attribute identifies the expiration time on or after which the secret must not be used.
By default, secrets do not expire.
We recommend you rotate secrets in the key vault and set an explicit expiration time for all secrets.
This ensures that the secrets cannot be used beyond their assigned lifetimes.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
