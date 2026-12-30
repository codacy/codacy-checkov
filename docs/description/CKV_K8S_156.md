ClusterRoles that grant permissions to approve CertificateSigningRequests should be minimized to reduce powerful identities in the cluster.
Approving CertificateSigningRequests allows one to issue new credentials for any user or group.
As such, ClusterRoles that grant permissions to approve CertificateSigningRequests are granting cluster admin privileges.
Minimize such ClusterRoles to limit the number of powerful credentials that if compromised could take over the entire cluster.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
