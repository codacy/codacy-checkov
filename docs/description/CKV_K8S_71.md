Use https for kubelet connections.
Connections from apiserver to kubelets could potentially carry sensitive data such as secrets and keys.
It is thus important to use in-transit encryption for any communication between the apiserver and kubelets.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
