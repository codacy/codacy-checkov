The *Azure Queue Storage* service stores messages that may be read by any client with access to the storage account.
A queue may contain an unlimited number of messages, each of which can be up to 64KB in size when using version 2011-08-18 or newer.
*Storage Logging* takes place server-side recording details in the storage account for both successful and failed requests.
These logs allow users to see the details of read, write, and delete operations against the queues.
*Storage Logging* log entries contain the following information about individual requests: timing information, for example start time, end-to-end latency, server latency, authentication details, concurrency information, and the size of request and response messages.
*Storage Analytics* logs contain detailed information about successful and failed requests to a storage service.
This information can be used to monitor individual requests and to diagnose issues with a storage service.
Requests are logged on a best-effort basis.
*Storage Analytics* logging is not enabled by default for your storage account.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
