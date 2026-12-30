AWS CloudTrail is a web service that records AWS API calls for an account, and makes those logs available to users and resources in accordance with IAM policies.
AWS Key Management Service (KMS) is a managed service that helps create and control the encryption keys used to encrypt account data.
It uses Hardware Security Modules (HSMs) to protect the security of encryption keys.
CloudTrail logs can be configured to leverage server-side encryption (SSE) and KMS customer created master keys (CMK) to further protect CloudTrail logs.
We recommend that CloudTrail logs are configured to use SSE-KMS, providing additional confidentiality controls on log data.
A given user must have S3 read permission on the corresponding log bucket and must be granted decrypt permission by the CMK policy.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
