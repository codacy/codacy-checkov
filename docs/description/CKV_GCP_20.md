Authorized networks allow whitelisting of specific CIDR ranges and permit IP addresses in those ranges to access the cluster master endpoint using HTTPS.
GKE uses both TLS and authentication to secure access to the cluster master endpoint from the public Internet.
This approach enables the flexibility to administer the cluster from anywhere.
We recommend you enable *master authorized networks* in GKE clusters.
Using authorized networks you will be able further restrict access to specified sets of IP addresses.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
