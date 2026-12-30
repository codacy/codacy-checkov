Containers rely on the traditional Unix security model granting explicit and implicit permissions to resources, through permissions granted to users and groups.
User namespaces are not enabled in Kubernetes.
The container's user ID table maps to the host's user table, and running a process as the root user inside a container runs it as root on the host.
Although possible, we do not recommend running as root inside the container.
Containers that run as root usually have far more permissions than their workload requires.
In case of compromise, an attacker can use these permissions to further an attack on the network.
Several container images use the root user to run PID 1.
An attacker will have root permissions in the container and be able to exploit mis-configurations.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
