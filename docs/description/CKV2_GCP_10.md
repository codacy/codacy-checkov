This policy identifies GCP Cloud Functions for which the HTTP trigger is not secured.
When you configure HTTP functions to be triggered only with HTTPS, user requests will be redirected to use the HTTPS protocol, which is more secure.
It is recommended to set the 'Require HTTPS' for configuring HTTP triggers while deploying your function.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
