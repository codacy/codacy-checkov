Enable client authentication on etcd service.
etcd is a highly-available key value store used by Kubernetes deployments for persistent storage of all of its REST API objects.
These objects are sensitive in nature and should not be available to unauthenticated clients.
You should enable the client authentication via valid certificates to secure the access to the etcd service.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
