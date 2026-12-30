The scheduler uses resource request information for containers in a pod to decide which node to place the pod on.
The kubelet enforces the resource limits set, so that the running container is not allowed to use more resource than the limit set.
If a process in the container tries to consume more than the allowed amount of memory, the system kernel terminates the process that attempted the allocation, with an out of memory (OOM) error.
With no limit set, kubectl allocates more and more memory to the container until it runs out.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
