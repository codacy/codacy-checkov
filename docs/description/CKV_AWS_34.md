*AWS::CloudFront::Distribution ViewerCertificate* determines the distribution's SSL/TLS configuration for communicating with viewers.
We recommend you use the *ViewerProtocolPolicy* parameter to enable secure HTTPS communication between clients and your CloudFormation templates.
Most browsers and clients released after 2010 support server name indication.
AWS recommends to accept HTTPS connections only from viewers that support SNI and advises against receiving HTTPS connections from all viewers, including those that do not support SNI, set SslSupportMethod.
This also results in additional monthly charges from CloudFront.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
