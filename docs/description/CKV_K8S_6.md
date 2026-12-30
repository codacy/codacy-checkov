In Kubernetes, a container's user ID table maps to the host's user table.
Running a process as the root user inside a container runs it as root on the host.
Many container images use the root user to run PID 1.
If PID 1 is compromised, an attacker has root permissions in the container, and any misconfigurations can be exploited.
Containers that run as root frequently have more permissions than their workload requires which, in case of compromise, could help an attacker further their exploits.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
