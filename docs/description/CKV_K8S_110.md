Explicitly set a service account private key file for service accounts on the controller manager.
To ensure that keys for service account tokens can be rotated as needed, a separate public/private key pair should be used for signing service account tokens.
The private key should be specified to the controller manager with --service-account-private-key-file as appropriate.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
