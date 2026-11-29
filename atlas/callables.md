# Callable registry

[Workflow atlas](README.md) · [Repository index](../README.md)

Two workflows use the same registered source, but ask different questions. Neither evaluation inherits the other's conclusions.

## Extraction: reconstruct the registered bytes

Use [exact source extraction](../callable-registry/extraction/README.md) to inspect the checked source and non-overwriting extraction.

```mermaid
flowchart TD
  S["Registered source, expected hash and profile"]
  Q{"Input identity matches?"}
  E["Extract into a new output directory"]
  V["Independently rebuild and check every line"]
  C{"Bytes and coverage agree?"}
  P["Retain extraction and manifest"]
  H["Stop and log mismatch or conflicting destination"]
  S --> Q
  Q -->|"yes"| E --> V --> C
  Q -->|"no"| H
  E -->|"destination already exists"| H
  C -->|"yes"| P
  C -->|"no"| H
```

The historical split is 197 plus 941 lines. The independent verifier checks quotation identity, coverage and exact rebuilt bytes without running the JavaScript. A wrong source hash, altered line or existing destination is a stop condition, not permission to modify the pinned source or overwrite prior output.

## Integration: follow state across three instances

Use the [integration example](../callable-registry/integration/README.md) to examine a local allowlisted factory and descriptor reconstruction.

```mermaid
flowchart TD
  F["Application registers a local factory"]
  O["Original created and called: count 1"]
  K["Clone count 1; call clone: count 2"]
  P["Call original separately: count 2"]
  D["Inspect the original descriptor"]
  Q{"Version, shape and allowed type acceptable?"}
  R["Rebuild and call: count 3; original stays 2"]
  H["Refuse unsupported input"]
  F --> O
  O --> K
  O --> P --> D --> Q
  Q -->|"yes in the worked example"| R
  Q -->|"no"| H
```

The clone and original advance independently. The rebuilt instance advances from the descriptor's state without another call to the original. These observations do not prove arbitrary descriptor safety, metadata forwarding or preservation of shared references. A descriptor is data; a separate application policy decides which factory, if any, can run.

