You can configure settings at the workgroup level, enforce control over the workgroup.
This only affects you if you run queries in the workgroup;
if you do, workgroup settings are used.
If a query runs in a workgroups and the workgroup overrides client-side settings, Athena uses the workgroup's settings for encryption.
It also overrides any other settings specified for the query in the console, by using API operations, or with drivers.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
