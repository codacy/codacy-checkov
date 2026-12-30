In some cases you may prefer to use a fixed version of an image, rather than update to newer versions.
Docker enables you to pull an image by its digest, specifying exactly which version of an image to pull.
Pulling using a digest allows you to "`pin`" an image to that version, and guarantee that the image you're using is always the same.
Digests also prevent race-conditions;
if a new image is pushed while a deploy is in progress, different nodes may be pulling the images at different times, so some nodes have the new image, and some have the old one.
Services automatically resolve tags to digests, so you don't need to manually specify a digest.

Source: [Prisma Cloud policy reference](https://github.com/PaloAltoNetworks/prisma-cloud-docs).
