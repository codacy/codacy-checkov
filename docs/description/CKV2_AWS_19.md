Ensure that an Elastic IP (EIP) is allocated for each NAT gateway that you want to deploy within your AWS account.
An EIP address is a static, public IP address designed for dynamic cloud computing.
You can associate an AWS EIP address with any EC2 instance, VPC ENI or NAT gateway.
A Network Address Translation (NAT) gateway is a device that helps enabling EC2 instances in a private subnet to connect to the Internet and prevent the Internet from initiating a connection with those instances.
With Elastic IPs, you can mask the failure of an EC2 instance by rapidly remapping the address to another instance launched in your VPC

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
