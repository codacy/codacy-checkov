Do not use token based authentication.
The token-based authentication utilizes static tokens to authenticate requests to the apiserver.
The tokens are stored in clear-text in a file on the apiserver, and cannot be revoked or rotated without restarting the apiserver.
Hence, do not use static token-based authentication.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
