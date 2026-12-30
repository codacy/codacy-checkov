Firewall rules setup fine grained allow/deny traffic policies to and from a virtual machine (VM).
Enabled rules are always enforced, and help protecting instances from unwanted traffic.
Firewall rules are defined at the network level, and only apply to the network where they are created.
Every VPC functions as a distributed firewall.
While firewall rules are defined at the network level, connections are allowed or denied on a per-instance basis.
A default network is pre-populated with firewall rules that allow incoming traffic to instances.
The *default-allow-rdp* rule permits ingress connections on TCP port 3389 from any source to any instance in the network.
We recommend you restrict or remove the *default-allow-rdp* rule when you no longer need it.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
