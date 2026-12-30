The Compute Engine instance cannot forward a packet unless the source IP address of the packet matches the IP address of the instance.
GCP will not deliver a packet with a destination IP address different to the IP address of the instance receiving the packet.
Both capabilities are required when using instances to help route packets.
To enable this source and destination IP check, disable the *canIpForward* field.
The *canIpForward* field allows an instance to send and receive packets with non-matching destination or source IPs.
We recommend the forwarding of data packets be disabled to prevent data loss and information disclosure.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
