AWS API gateway methods are by default publicly accessible.
All of the methods configured as part of the API should be protected by an Authorizer or an API key.
Unprotected API's can lead to data leaks and security breaches.
We recommend you configure a custom authorizer OR an API key for every method in the API Gateway.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
