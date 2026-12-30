PostgreSQL can create a temporary file for actions such as sorting, hashing and temporary query results when these operations exceed *work_mem*.
The *log_temp_files* flag controls logging names and the file size when it is deleted.
Configuring *log_temp_files* to zero (*0*) causes all temporary file information to be logged, while positive values log only files whose size are greater than or equal to the specified number of kilobytes.
A value of *-1* disables temporary file information logging.
We recommend you set the *log_temp_files* database flag for Cloud SQL PostgreSQL instances is set to zero (*0*).
If temporary files are not logged, it may be difficult to identify potential performance issues caused by either poor application coding, or deliberate resource starvation attempts.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
