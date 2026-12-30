The Azure Key Vault enables users to store and use cryptographic keys within the Microsoft Azure environment.
The exp (expiration time) attribute identifies the expiration time on or after which the key *must not* be used for a cryptographic operation.
Keys are not set to expire by default.
We recommend you rotate keys in the key vault and set an explicit expiration time for all keys in the Azure Key Vault.
This ensures that the keys cannot be used beyond their assigned lifetimes.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
