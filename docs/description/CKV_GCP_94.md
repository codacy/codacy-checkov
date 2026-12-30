Cloud Dataflow in GCP is a service used for streaming and batch data processing.
A Dataflow job consists of at least one management node and one compute node (both are GCE VMs).
By default, these nodes are configured with public IPs that allow them to communicate with the public internet, but this also means they increase your potential attack surface by being publicly accessible.
We recommend you remove the public IPs for your Dataflow jobs.
View the https://cloud.google.com/dataflow/docs/guides/routes-firewall#internet_access_for[official Google documentation] for the currently supported internet access configuration options.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
