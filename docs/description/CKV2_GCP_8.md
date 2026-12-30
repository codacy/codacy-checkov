GCP Cloud KMS key rings contain your encryption keys, and allowing anonymous or public access to a key ring grants permissions for anyone to access the cryptokeys stored inside the ring.
CryptoKeys should only be accessed by trusted parties because they are commonly used to protect sensitive data.
We recommend you ensure anonymous and public access to KMS key rings is not allowed.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
