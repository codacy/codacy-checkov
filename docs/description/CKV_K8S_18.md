Pods share many resources, so it could make sense to share a process namespace.
Some container images may expect to be isolated from other containers.
Not sharing IPC namespaces  helps ensure isolation.
Containers in different pods have distinct IP addresses and will need special configuration to communicate by IPC.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
