Docker runs through a non-networked UNIX socket.
In daemon mode it only allows connections from clients authenticated by a certificate signed by that CA.
This socket can be mounted by other containers unless correct permissions are in place.
Once mounted, the socket can be used to spin up any container, create new images, or shut down existing containers.
To protect the docker socket daemon running in a container, set appropriate SELinux/AppArmor profiles to limit containers mounting this socket.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
