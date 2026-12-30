ClusterRoles that grant write permissions over admission webhook should be minimized to reduce powerful identities in the cluster.
Validating admission webhooks can read every object admitted to the cluster, while mutating admission webhooks can read and mutate every object admitted to the cluster.
As such, ClusterRoles that grant control over admission webhooks are granting near cluster admin privileges.
Minimize such ClusterRoles to limit the number of powerful credentials that if compromised could take over the entire cluster.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
