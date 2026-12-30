Role or ClusterRoles that grant permissions to escalate Roles or ClusterRoles should be minimized to reduce powerful identities in the cluster.
Such Roles and ClusterRoles can add arbitrary permissions to arbitrary identities.
Escalating Roles can add permissions over a namespace, while escalating ClusterRoles can add permissions over the entire cluster.
Minimize such Roles and ClusterRoles to limit the number of powerful credentials that if compromised could escalate privileges and possibly take over the entire cluster.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
