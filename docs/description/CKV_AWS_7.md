AWS Key Management Service (KMS) allows customers to rotate the backing key.
This is where key material is stored within the KMS, and tied to the key ID of the Customer Created customer master key (CMK).
The backing key is used to perform cryptographic operations such as encryption and decryption.
Automated key rotation currently retains all prior backing keys, allowing decryption of encrypted data to take place transparently.
We recommend you enable CMK key rotation to help reduce the potential impact of a compromised key.
Data encrypted with a new key cannot be accessed with a previous key, that may have been exposed.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
