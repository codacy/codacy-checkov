Security groups are stateful and provide filtering of ingress/egress network traffic to AWS resources.
We recommend that security groups do not allow unrestricted ingress access to port 3389.
Removing unfettered connectivity to remote console services, such as SSH, reduces a server's exposure to risk.


*Rationale Removing unfettered connectivity to remote console services, such as RDP, reduces a server's exposure to risk.*

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
