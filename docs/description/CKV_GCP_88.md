Firewall rules setup fine grained allow/deny traffic policies to and from a virtual machine (VM).
Enabled rules are always enforced and help protect instances from unwanted traffic.
Firewall rules are defined at the network level, and only apply to the network where they are created.
While firewall rules are defined at the network level, connections are allowed or denied on a per-instance basis.
Additionally, it is possible to create firewall rules that allow ingress traffic from any source on the  internet.
This firewall rule may be useful for troubleshooting but can inadvertently allow malicious or unwanted access to your instances.
One such insecure firewall rule is for MySQL databases running on port TCP 3306.
We recommend you restrict or remove the the `0.0.0.0/0` MySQL firewall rule when you no longer need it.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
