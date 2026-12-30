This check is designed to examine AWS IAM policy documents to ensure that GitHub Actions OIDC trust policies only allow actions from a specific, known organization. It checks whether a GitHub Actions based OIDC IAM assume role policy doesn't contain a condition to filter access to only a specific GitHub org/repo, allowing every GitHub account to assume the role.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
