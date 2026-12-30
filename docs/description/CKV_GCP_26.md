Flow Logs capture information about IP traffic going to and from network interfaces.
This information can be used to detect anomalous traffic and insight about security workflows.
You can view and retrieve flow log data in Stackdriver Logging.
VPC networks and subnetworks provide logically isolated and secure network partitions to launch Google Cloud Platform (GCP) resources.
When Flow Logs are enabled for a subnet, VMs within that subnet report on all Transmission Control Protocol (TCP) and User Datagram Protocol (UDP) flows.
Each VM samples the inbound and outbound TCP and UDP flows it sees, whether the flow is to or from another VM, a host in the on-premises datacenter, a Google service, or a host on the Internet.
If two GCP VMs are communicating and both are in subnets that have VPC Flow Logs enabled, both VMs report the flows.
We recommended you set *Flow Logs* to *On* to capture this data.
Because the volume of logs may be high, you may wish to enable flow logs only for business-critical VPC Network Subnets.
Flow Logs supports the following use cases:
* Network monitoring
* Understanding network usage and optimizing network traffic expenses
* Network forensics
* Real-time security analysis

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
