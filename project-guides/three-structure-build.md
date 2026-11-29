# Three-Structure Generative Build: start with a check

**Put a build plan on trial.** Begin with the master build guide, then use the [populated document-index example](../three-structure-generative-build/examples/document-index/README.md) to see what the bootstrap actually produces: normalized declarations, a Shadow blueprint, and a blocked queue. Compare those outputs with the proposed Building boundary. A completed compile does not create product code.

```mermaid
flowchart TD
  accTitle: Where the Three-Structure bootstrap stops
  accDescr: The Scaffold supplies accepted declarations. The available Shadow bootstrap produces a blueprint and blocked queue. Emitting to the Building requires separately reviewed implementation and acceptance.
  S["Scaffold<br/>Declared scope and dependencies"]
  Q{"Declarations resolve?"}
  H["Hold<br/>Resolve the missing declaration"]
  D["Shadow bootstrap<br/>Blueprint and blocked queue"]
  B["Building<br/>No code emission in this release"]
  S --> Q
  Q -->|"no"| H
  Q -->|"yes"| D
  D -.->|"separate implementation and approval"| B
```

| Structure | Read it for | Stop before |
| --- | --- | --- |
| Scaffold | Decisions, authority, dependencies and test obligations | Treating an unresolved declaration as approved |
| Shadow | Derived ordering, expected outputs and verification | Running an unreviewed generator or ignoring a blocked item |
| Building | The intended destination for separately accepted outputs | Treating the reference bootstrap as an emitter or promotion runner |

See the [master build guide](../three-structure-generative-build/000_MASTER_BUILD_GUIDE.md) for which steps are requirements rather than implemented capabilities.

[Project README](../three-structure-generative-build/README.md) · [Published integrity list](../three-structure-generative-build/PACKAGE_MANIFEST.sha256) · [All project guides](README.md)

This is a checkout-side companion. The [refreshed project README](../three-structure-generative-build/README.md) links directly to the layer guides. The [pinned v1.0 snapshot](https://github.com/dastardlyrat/workflows/tree/611e2321746a8ba65bd66e8f3a3693a9a0567949/three-structure-generative-build) preserves the original README and manifest.
