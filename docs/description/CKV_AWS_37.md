Amazon EKS control plane logging provides valuable diagnostic logs for all control plane related actions.
Logging streams include cover for the following modules:

. Kubernetes API server component logs (api) see kube-apiserver in the Kubernetes documentation.

. Audit (audit).
Kubernetes audit logs provide a record of the individual users, administrators, or system components that have affected your cluster.
For more information, see Auditing in the Kubernetes documentation.

. Authenticator (authenticator).
For more information, see *authorization* in the Kubernetes documentation.

. Controller manager (controllerManager).
For more information, see *kube-controller-manager* in the Kubernetes documentation.

. Scheduler (scheduler).
For more information, see *kube-scheduler* in the Kubernetes documentation.
Amazon EKS control plane logging is used to detect anomalous configuration activity by your customer.
It is used to track configuration changes conducted manually and programmatically, and trace back unapproved changes.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
