Using the Linux capabilities feature you can grant certain privileges to a process without granting all the privileges of the root user.
Added capabilities entitle containers in a pod with additional privileges that can be used to change core processes and networking settings of a cluster.
We recommend you only use privileges that are required for the proper function of the cluster.
To add or remove Linux capabilities for a container, you can include the capabilities field in the *securityContext* section of the container manifest.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
