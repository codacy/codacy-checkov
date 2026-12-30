Auto-repairing mode in GKE is an automated service that identifies and repairs a failing node to maintain a healthy running state.
GKE makes periodic checks on the health state of each node in the cluster.
If a node fails consecutive health checks over an extended time period, GKE initiates a repair process for that node.
We recommend automatic node repair is enabled on kubernetes clusters to provide continued operation of mission critical nodes and ensuring applications are operating based on their pre-defined specs, minimized downstream failures and redundant alerting and triage.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
