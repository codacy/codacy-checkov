In Amazon ElastiCache, the Redis authentication command asks users to enter a password prior to being granted permission to execute Redis commands on a password-protected server.
Authentication can only be enabled when you are creating clusters with the in-transit encryption option enabled.
When Redis authentication is enabled, users are required to pass through an additional layer of authentication before gaining access to the server and gaining permission to perform actions.
We recommend that all data stored in the ElastiCache Replication Group is securely encrypted in-transit with an authentication token.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
