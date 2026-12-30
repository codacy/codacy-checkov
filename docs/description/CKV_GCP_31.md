When an instance is configured with *Compute Engine default service account* with Scope *Allow full access to all Cloud APIs*, based on IAM roles assigned to the user(s) accessing Instance, it may result in privilege escalation.
For example, a user may have permission to perform cloud operations and API calls that they are not required to perform.
Along with the ability to optionally create, manage and use user managed custom service accounts, Google Compute Engine provides default service account *Compute Engine default service account* for an instances to access necessary cloud services.
*Project Editor* role is assigned to *Compute Engine default service account* for this service account to have almost all capabilities over all cloud services, except billing.
When *Compute Engine default service account* is assigned to an instance it can operate in three scopes:

. *Allow default access*: Allows only minimum access required to run an Instance (Least Privileges).

. *Allow full access to all Cloud APIs*: Allows full access to all the cloud APIs/Services (too much access).

. *Set access for each API*: Allows Instance administrator to choose only those APIs that are needed to perform specific business functionality expected by instance.
We recommend you do not assign instances to default service account *Compute Engine default service account* with Scope *Allow full access to all Cloud APIs*.
This supports the principle of least privileges and helps prevent potential privilege escalation,

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
