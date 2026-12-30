DNSSEC is a feature of the Domain Name System (DNS) that authenticates responses to domain name lookups.
There are several advanced DNSSEC configuration options you can use if DNSSEC is enabled for your managed zones.
These include: unique signing algorithms, denial of existence and the ability to use record types that require or recommend DNSSEC for their use.
When enabling DNSSEC for a managed zone, or creating a managed zone with DNSSEC, you can select the DNSSEC signing algorithms and the denial-of-existence type.
We do not recommend you use RSASHA1 unless you need it for compatibility reasons;
there is no security advantage to using it with larger key lengths.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
