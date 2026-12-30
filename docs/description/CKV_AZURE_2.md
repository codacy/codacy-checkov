Azure encrypts data disks by default Server-Side Encryption (SSE) with platform-managed keys [SSE with PMK].
It is recommended to use either SSE with Azure Disk Encryption [SSE with PMK+ADE] or Customer Managed Key [SSE with CMK] which improves on platform-managed keys by giving you control of the encryption keys to meet your compliance needs.
Encryption does not impact the performance of managed disks and there is no additional cost for the encryption.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
