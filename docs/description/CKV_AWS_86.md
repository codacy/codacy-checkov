Cloudfront access logs contain detailed information (requested object name, date and time of the access, client IP, access point, error code, etc) about each request made for your web content.
This information can be extremely useful during security audits, or as input data for various analytics/reporting tools.
Pairing with Lambda and WAF logs could help expedite a response process and possibly enable blocking requests coming from IP addresses that generate multiple errors.
These spikes in errors could possibly indicate they were made by attackers trying to find vulnerabilities within your web application.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
