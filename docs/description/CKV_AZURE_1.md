SSH is an encrypted connection protocol that allows secure sign-ins over unsecured connections.
SSH is the default connection protocol for Linux VMs hosted in Azure.
Using secure shell (SSH) key pairs, it is possible to spin up a Linux virtual machine on Azure that defaults to using SSH keys for authentication, eliminating the need for passwords to sign in.
We recommend connecting to a VM using SSH keys.
Using basic authentication with SSH connections leaves VMs vulnerable to brute-force attacks or guessing of passwords.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
