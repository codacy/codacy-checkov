In GitLab, permissions are fundamentally defined around the idea of having read or write permission to the repository and branches.
To impose further restrictions on certain branches, they can be protected.
When you perform more complex operations, for example, squash commits, reset or rebase your branch, you must force an update to the remote branch.
These operations imply rewriting the commit history of the branch.
Forcing an update is not recommended when you're working on shared branches.
You can enable force push on a protected branch, but this is ill-advised.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
