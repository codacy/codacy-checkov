Azure Web Apps by default allows sites to run under both HTTP and HTTPS, and can be accessed by anyone using non-secure HTTP links.
Non-secure HTTP requests can be restricted and all HTTP requests redirected to the secure HTTPS port.
We recommend you enforce HTTPS-only traffic to increase security.
This will redirect all non-secure HTTP requests to HTTPS ports.
HTTPS uses the SSL/TLS protocol to provide a secure connection, which is both encrypted and authenticated.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
