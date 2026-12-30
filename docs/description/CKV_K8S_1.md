When process namespace sharing is enabled, processes in a container are visible to all other containers in that pod.
This feature can enable configuring cooperating containers that do not include debugging tools, such as a logger sidecar container or troubleshooting container images.
Sharing the host process ID namespace breaks the isolation between container images and can make processes visible to other containers in the pod.
This includes all information in the */proc* directory, which can sometimes include passwords or keys, passed as environment variables.
We recommend you do not admit containers wishing to share the host process ID namespace.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
