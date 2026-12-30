Role or ClusterRoles that grant permissions to bind RoleBindings or ClusterRoleBindings should be minimized to reduce powerful identities in the cluster.
Such Roles and ClusterRoles can attach existing permissions (Roles and ClusterRoles) to arbitrary identities.
RoleBindings grant permissions over a namespace, while ClusterRoleBindings grant permissions over the entire cluster.
Minimize such Roles and ClusterRoles to limit the number of powerful credentials that if compromised could escalate privileges and possibly take over the entire cluster.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
