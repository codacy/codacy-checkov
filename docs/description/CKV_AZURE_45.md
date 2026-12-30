The Azure VM metadata field *customData* allows custom code to run right after the VM is launched.
It contains code exposed to any entity which has the most basic access to the VM, including read-only of configurations.
The code is not encrypted.
We recommend you use Azure Key Vault to access secrets from the VM.
Removing secrets from unencrypted places which can be easily accessed reduces the risk of passwords, private keys and more from being exposed to third parties.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
