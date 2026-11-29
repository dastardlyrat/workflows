# Callable registry: integration: start with a check

**Follow the counts, not just the return value.** The supplied Node example returns the same arithmetic result on each call. The useful evidence is the count after the original, clone, original again, and descriptor rebuild are invoked. Compare those observations against the recorded table before adapting the factory.

**When to stop:** the descriptor is unfamiliar or crosses the trusted local registry boundary. Do not treat it as permission to install or invoke code. For exact bytes without execution, use the [extraction reading path](callable-extraction.md).

[Project README](../callable-registry/integration/README.md) · [Published integrity list](../callable-registry/integration/MANIFEST.sha256) · [All project guides](README.md)

This is a checkout-side companion. The project README and its published integrity list are unchanged; this guide is not part of the packaged snapshot.
