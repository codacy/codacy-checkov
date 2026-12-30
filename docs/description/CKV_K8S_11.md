Kubernetes allows administrators to set CPU quotas in namespaces, as hard limits for resource usage.
Containers cannot use more CPU than the configured limit.
Provided the system has CPU time free, a container is guaranteed to be allocated as much CPU as it requests.
CPU quotas are used to ensure adequate utilization of shared resources.
A system without managed quotas could eventually collapse due to  inadequate resources for the tasks it bares.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
