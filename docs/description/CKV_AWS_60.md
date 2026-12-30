The IAM role is an identity with specific permissions.
An IAM role is similar to an IAM user: it has an AWS identity with permission policies that determine what the identity can and cannot do in AWS.
When a user assumes a role, it is provided with temporary security credentials for a bounded session.
The list of principals able to assume a role should be limited as much as possible, and should not include "*", meaning that any authenticated identity across all of AWS can assume the role.
We recommend that you define fine-grained roles for specific services or principles.
For example, when setting up an AWS service role it is recommended to include only the permissions required for the service to access the AWS resources required.
Alternatively, you can use a principal as an entity that can perform actions and access resources.
The main benefit of the principal entity is to limit the use of wildcards in the policy document.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
