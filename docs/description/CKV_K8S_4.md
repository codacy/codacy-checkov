In a Kubernetes cluster, every pod gets its own IP address.
Pods can be treated much like VMs or physical hosts from the perspectives of port allocation, naming, service discovery, load balancing, application configuration, and migration.
Sharing the host network namespace breaks the isolation between container images and can make the host visible to other containers in the pod.
In some cases, pods in the host network of a node can communicate with all pods on all nodes without using network address translation (NAT).

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
