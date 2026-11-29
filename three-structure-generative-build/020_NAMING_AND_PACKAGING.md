# Naming and package policy

Ordering bands: 000–099 outer governance; 100–199 Scaffold; 200–299 Shadow; 300–799 Building; 800–899 migration; 900–999 validation and handoff. Use stable IDs unrelated to presentation order. Version project snapshots, tool implementations and release candidates independently. IDs are unique within their registries; paths use relative portable components. Never put personal names or workstation paths in distributed records. Use explicit `UNCONFIGURED`, `BLOCKED`, `QUARANTINED` or `NOT_APPLICABLE` states rather than unspecified values.

Manifest scope: all regular package files except `PACKAGE_MANIFEST.sha256` itself. Manifest lines are SHA-256 plus two spaces plus relative POSIX path. Reject extra, missing or changed files; reject symlinks in controlled zones. Keep mutable work outside sealed packages. ZIP metadata is normalized; source fingerprints from unrelated projects are not distributed. A manifest does not prove signer identity.
