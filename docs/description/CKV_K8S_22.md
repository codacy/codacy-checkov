A read-only root filesystem helps to enforce an immutable infrastructure strategy.
The container should only write on mounted volumes that can persist, even if the container exits.
Using an immutable root filesystem and a verified boot mechanism prevents against attackers from "owning" the machine through permanent local changes.
An immutable root filesystem can also prevent malicious binaries from writing to the host system.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
