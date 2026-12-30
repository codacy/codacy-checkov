Restricting default network access helps to provide an additional layer of security.
By default, storage accounts accept connections from clients on any network.
To limit access to selected networks, the default action must be changed.
We recommend you configure storage accounts to *deny* access to traffic from all networks, including internet traffic.
At an appropriate time, access can be granted to traffic from specific Azure Virtual networks, allowing a secure network boundary for specific applications to be built.
Access can also be granted to public internet IP address ranges enabling connections from specific internet or on-premises clients.
When network rules are configured only applications from allowed networks can access a storage account.
When calling from an allowed network applications continue to require authorization, such as a valid access key or SAS token, to access the storage account.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
