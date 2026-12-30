Google Cloud Key Management Service stores cryptographic keys in a hierarchical structure designed for access control management.
The format for the rotation schedule depends on the client library used.
In Terraform, the rotation period unit must be seconds.
A key is a named object representing a cryptographic key used for a specific purpose, including data protection.
The key material, the actual bits used for encryption, can change over time as new key versions are created.
A collection of files could be encrypted with the same key and people with decrypt permissions on that key would be able to decrypt those files.
We recommend you set a key rotation period, including start time.
A key can be created with a specified rotation period, which is the time when new key versions are generated automatically.
A key can also be created with a specified next rotation time.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
