Do not bind to insecure port.
Setting up the apiserver to serve on an insecure port would allow unauthenticated and unencrypted access to your master node.
This would allow attackers who could access this port, to easily take control of the cluster.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
