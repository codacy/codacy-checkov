By default, Lambda runs functions in a secure VPC with access to AWS services and the internet.
Lambda owns this VPC, which isn't connected to the account's default VPC.
Internet access from a private subnet requires Network Address Translation (NAT).
To give your function access to the internet, route outbound traffic to a NAT gateway in a public subnet.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
