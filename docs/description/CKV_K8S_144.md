Protect tuned kernel parameters from overriding kubelet default kernel parameter values.
Kernel parameters are usually tuned and hardened by the system administrators before putting the systems into production.
These parameters protect the kernel and the system.
Your kubelet kernel defaults that rely on such parameters should be appropriately set to match the desired secured system state.
Ignoring this could potentially lead to running pods with undesired kernel behavior.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
