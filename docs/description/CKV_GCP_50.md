The *local_infile* database flag controls the server-side LOCAL capability for LOAD DATA statements.
Depending on the *local_infile* setting, the server refuses or permits local data loading by clients that have LOCAL enabled on the client side.
To explicitly cause the server to refuse LOAD DATA LOCAL statements start *mysqld* with *local_infile* disabled, regardless of how client programs and libraries are configured at build time or runtime.
*local_infile* can also be set at runtime.
We recommended you set the *local_infile* database flag for a Cloud SQL MySQL instance to *off* to address the security issues associated with the flag.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
