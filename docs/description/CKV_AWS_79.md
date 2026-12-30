The Instance Metadata Service (IMDS) is an on-instance component used by code on the instance to securely access instance metadata.

You can access instance metadata from a running instance using one of the following methods:

* Instance Metadata Service Version 1 (IMDSv1) -- a request/response method
* Instance Metadata Service Version 2 (IMDSv2) -- a session-oriented method

As a request/response method IMDSv1 is prone to local misconfigurations:

* Open proxies, open NATs and routers, server-side reflection vulnerabilities.
* One way or another, local software might access local-only data.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
