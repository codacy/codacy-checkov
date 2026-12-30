The Principal element specifies the user, account, service, or other entity that is allowed or denied access to a resource.
In Amazon S3, a Principal is the account or user who is allowed access to the actions and resources in the statement.
When added to a bucket policy, the principal is the user, account, service, or other entity that is the recipient of this permission.
When you set the wildcard ("_") as the Principal value you essentially grant permission to everyone.
This is referred to as anonymous access.
The following statements are all considered Anonymous Permissions.

```shell
## Example 1
"Principal":"*"

## Example 2
"Principal":{"AWS":"*"}

## Example 2
"Principal":{"AWS":["*", ...]}
```


When you grant anonymous access, anyone in the world can access your bucket.
It is highly recommend to *never* grant any kind of anonymous write access to your S3 bucket.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
