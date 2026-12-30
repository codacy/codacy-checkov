Pub/Sub is commonly used for asynchronous communication for applications in GCP.
Messages are published to a *Pub/Sub Topic* and the ability to publish a message is controlled via IAM policies.
It is possible to make *Pub/Sub Topics* publicly or anonymously accessible.
Public notification topics can expose sensitive data and are a target for data exfiltration.
We recommend you ensure that neither anonymous or public access to *Pub/Sub Topics* is allowed.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
