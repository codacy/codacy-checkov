Private clusters enable isolation of nodes from any inbound and outbound connectivity to the public internet.
This is achieved as the nodes have internal RFC 1918 IP addresses only.
In private clusters, the cluster master has private and public endpoints.
You can configure which endpoint should be enabled or disabled to control access to the public internet.
We recommend you enable private cluster when creating Kubernetes clusters.
By creating a private cluster, the nodes will have a reserved set of IP addresses, ensuring their workloads are isolated from the public internet.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
