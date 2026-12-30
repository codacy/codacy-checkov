Do not bind the scheduler service to non-loopback insecure addresses.
The Scheduler API service which runs on port 10251/TCP by default is used for health and metrics information and is available without authentication or encryption.
As such it should only be bound to a localhost interface, to minimize the cluster's attack surface.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
