NET_RAW capability allows the binary to use RAW and PACKET sockets as well as binding to any address for transparent proxying.
The _ep_ stands for "`effective`" (active) and "`permitted`" (allowed to be used).
With Docker as the container runtime NET_RAW capability is enabled by default and may be misused by malicious containers.
We recommend you define at least one PodSecurityPolicy (PSP) to prevent containers with NET_RAW capability from launching.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
