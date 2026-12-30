Defining a network policy helps ensure that a compromised front-end service in your application cannot communicate directly with an external interface, for example, a billing or an accounting service several levels down.
Network policy rules can ensure that Pods and Services in a given namespace cannot access other Pods or Services in a different namespace.
We recommend you enable Network Policy on kubernetes engine clusters to determine which Pods and Services can access one another inside your cluster.
This ensures only the required services are communicating and no explicitly indicated traffic is able to reach private clusters.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
