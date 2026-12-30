Every Kubernetes installation has a service account called _default_ that is associated with every running pod.
Similarly, to enable pods to make calls to the internal API Server endpoint, there is a *ClusterIP* service called _Kubernetes_.
This combination makes it possible for internal processes to call the API endpoint.
We recommend that users create their own user-managed service accounts and grant the appropriate roles to each service account.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
