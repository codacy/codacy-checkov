Reject creating objects in a namespace that is undergoing termination.
Setting admission control policy to NamespaceLifecycle ensures that objects cannot be created in non-existent namespaces, and that namespaces undergoing termination are not used for creating the new objects.
This is recommended to enforce the integrity of the namespace termination process and also for the availability of the newer objects.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
