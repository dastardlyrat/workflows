# Delivery, downloads and integrity

[Workflow atlas](README.md) · [Repository index](../README.md)

The repository offers ordinary ZIPs, split archives and checkout manifests. Each asserts a different kind of identity. This map does not determine permission to share the material.

## Choose the verification boundary

Start from the [downloads table](../README.md#downloads-and-integrity). Read the package-specific digest or manifest before handling the output.

```mermaid
flowchart TD
  S["Identify the package and stated digest scope"]
  Q{"How is the material delivered?"}
  Z["Single ZIP: verify the published archive digest"]
  P["Split ZIP: verify parts and the assembled archive"]
  C["Checkout: verify the package directory manifest"]
  V{"Does the selected check pass?"}
  H["Stop; keep prior bytes and recheck the missing item"]
  U["Inspect content under separate use and rights terms"]
  S --> Q
  Q --> Z --> V
  Q --> P --> V
  Q --> C --> V
  V -->|"yes"| U
  V -->|"no"| H
```

Download hashes apply to the shipped archives or listed parts; a checkout manifest applies to its own declared files. A readable public guide can differ from the version inside a preserved ZIP. Review rights, metadata and distribution separately. A checksum match is not proof of authorship, safety, or completeness.

## Reassemble a split study without guessing parts

The [Kondar download guide](../downloads/kondar-forensic/README.md) lists 16 parts. The [African grey guide](../graphic-media/african-grey-study/README.md#download-the-study) lists six. Use the matching instructions and checksums; do not mix packages.

```mermaid
flowchart TD
  L["Select one package and retain exact part names"]
  P{"All expected parts present?"}
  H["Stop and replace missing or mismatched parts"]
  V{"Part checks match?"}
  A["Assemble in documented numeric order"]
  Q{"Complete archive digest matches?"}
  O["Open only the verified archive under its use terms"]
  L --> P
  P -->|"no"| H
  P -->|"yes"| V
  V -->|"no"| H
  V -->|"yes"| A --> Q
  Q -->|"no"| H
  Q -->|"yes"| O
  H -.->|"retry with the same package"| L
```

Keep part names and order as supplied. Use the package's provided reassembly tool and checksum list. If any part or final archive check fails, stop rather than silently treating the output as reconstructable. The African grey kit is personal-use only under its stated notice.

