Readiness Probe is a Kubernetes capability that enables teams to make their applications more reliable and robust.
This probe regulates under what circumstances the pod should be taken out of the list of service endpoints so that it no longer responds to requests.
In defined circumstances the probe can remove the pod from the list of available service endpoints.
Using the Readiness Probe ensures teams define what actions need to be taken to prevent failure and ensure recovery in case of unexpected errors.
https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/[Kubernetes.io Documentation]

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
