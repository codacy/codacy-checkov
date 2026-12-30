It is recommended that Cloud Audit Logging is configured to track all admin activities and read, write access to user data.
Cloud Audit Logging maintains two audit logs for each project, folder, and organization: Admin Activity and Data Access.

. Admin Activity logs contain log entries for API calls or other administrative actions that modify the configuration or metadata of resources.
Admin Activity audit logs are enabled for all services and cannot be configured.

. Data Access audit logs record API calls that create, modify, or read user-provided data.
These are disabled by default and should be enabled.
There are three kinds of Data Access audit log information:
** Admin read: Records operations that read metadata or configuration information.
Admin Activity audit logs record writes of metadata and configuration information that cannot be disabled.
** Data read: Records operations that read user-provided data.
o Data write: Records operations that write user-provided data.
It is recommended to have an effective default audit config configured in such a way that:

. logtype is set to DATA_READ (to log user activity tracking) and DATA_WRITES (to log changes/tampering to user data).

. audit config is enabled for all the services supported by the Data Access audit logs feature.

. Logs should be captured for all users, i.e., there are no exempted users in any of the audit config sections.
This will ensure overriding the audit config will not contradict the requirement.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
