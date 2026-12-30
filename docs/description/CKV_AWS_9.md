Password policies are used to enforce the creation and use of password complexity.
Your IAM password policy should require passwords to be rotated or expired within a specified timeframe, we recommend passwords expire after 90 days or less.

Reducing the lifetime of a password by enforcing regular password changes increases account resilience towards:

* Brute force attack.
* Passwords being stolen or compromised, sometimes without your knowledge.
* Web filters and proxy servers intercepting and recording traffic, including encrypted data.
* Use of the same user password across work, email, and personal systems.
* End user workstations compromised by a keystroke logger.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
