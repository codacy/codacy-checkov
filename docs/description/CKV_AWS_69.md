Brokers created without public accessibility cannot be accessed from outside of your VPC.
This greatly reduces your broker's susceptibility to DDoS attacks from the internet.
Public Amazon MQ brokers can be accessed directly, outside of a VPC, allowing every EC2 on the Internet to reach your brokers through their public endpoints.
This can increase the opportunity for malicious activity such as cross-site scripting and clickjacking attacks.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
