GKE enables users to select the operating system image that runs on each node.
You can also upgrade an existing cluster to use a different node image type.
GKE supports several OS images using the main container runtime directly integrated with Kubernetes, including *cos_containerd* and *ubuntu_containerd*.
We recommend you use *cos_containerd* and *ubuntu_containerd* to enhance node security.
*Containerd* is an industry-standard container runtime component that regularly updates security fixes and patches, providing better support, security, and stability than other images.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
