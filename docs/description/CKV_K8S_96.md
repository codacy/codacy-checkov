Validate service account before validating token.
If `--service-account-lookup` is not enabled, the apiserver only verifies that the authentication token is valid, and does not validate that the service account token mentioned in the request is actually present in etcd.
This allows using a service account token even after the corresponding service account is deleted.
This is an example of time of check to time of use security issue.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
