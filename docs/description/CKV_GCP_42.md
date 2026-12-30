A service account is a special Google account that belongs to an application or a VM, not to an individual end-user.
The application uses the service account to call the service's Google API so that users are not directly involved.
Service accounts represent service-level security of application or VM Resources, determined by the roles assigned to them.
Enrolling *ServiceAccount* with Admin rights gives full access to an assigned application or a VM.
A ServiceAccount Access holder can perform critical actions, such as delete and update change settings, without user intervention.
We recommend you do not grant Admin privileges for *ServiceAccount*.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
