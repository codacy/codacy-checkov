Memory resources can be defined using values from bytes to petabytes, it is common to use mebibytes.
If you configure a memory request that is larger than the amount of memory on your nodes, the pod will never be scheduled.
When specifying a memory request for a container, include the *resources:requests* field in the container's resource manifest.
To specify a memory limit, include *resources:limits*.
Setting memory requests enforces a memory limit for a container.
A container is guaranteed to have as much memory as it requests, but is not allowed to use more memory than the limit set.
This configuration may save resources and prevent an attack on an exploited container.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
