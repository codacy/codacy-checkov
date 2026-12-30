The host IPC namespace controls whether a pod's containers can be shared.
You can administer cluster-level restrictions to ensure that containers remain isolated using *PodSecurityPolicy* and ensuring *hostIPC* is set to *False*.
Preventing sharing of host *PID/IPC* namespace, networking, and ports ensures proper isolation between Docker containers and the underlying host.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
