IAM policies are the means by which privileges are granted to users, groups, and roles.
Standard security practice is to grant _least privilege_ this is granting only the permissions required to perform a task.
Providing full administrative may expose resources to potentially unwanted actions.
We recommend:

* You determine what users need to do, then craft policies allowing them to perform only those tasks.
* You do not allow all users full administrative privileges.
* You start with a minimum set of permissions and grant additional permissions as necessary.
* IAM policies that have a statement with Effect: Allow with Action: * over Resource: * are removed.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
