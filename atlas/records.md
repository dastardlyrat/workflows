# Local task records and catalogs

[Workflow atlas](README.md) · [Repository index](../README.md)

Choose the record you need to inspect or recover. None of these workflows executes tasks described in the records.

| What are you handling? | Route | Output |
| --- | --- | --- |
| Task decisions and a board | [Todo Workspace](#todo-workspace-decide-record-reconcile) | A reconciled board and task history |
| A file catalog | [Knowledge Core](#knowledge-core-choose-what-is-retained) | Searchable occurrences or a verified catalog snapshot |
| A whole local workspace | [Generic LLM Workspace Bootstrap](#generic-llm-workspace-bootstrap-preserve-and-restore) | A separate copy of workspace records, pending review |

## Todo Workspace: decide, record, reconcile

The [local-only Todo Workspace](../todo-workspace/README.md) starts with empty data. Review the [local contract](../todo-workspace/Todo/workspace-workflow-meta/docs/WORKFLOW.md) before extending the rules.

```mermaid
flowchart TD
  T["Task record, source pins and local checklist"]
  Q{"Identity, pins and checkpoint admissible?"}
  H["Hold conflicting or interrupted writes for review"]
  R["Evaluate ordered rules and record state with reason"]
  S["Sync known checkboxes; check alignment"]
  E["Produce report or master export"]
  A["Observe actual work outcome separately"]
  T --> Q
  Q -->|"missing, changed or interrupted"| H
  Q -->|"clear"| R --> S --> E
  A -.->|"reviewed outcome supports a new state record"| R
```

For a worked example, [try the checkbox drift lab](../project-guides/todo-workspace.md).

The rules prioritize board identity, source-pin problems and uncertain origin before ordinary state decisions. A checkpoint and lock support local write checks but do not provide automatic rollback or distributed synchronization. A done mark is a record of a decision, not proof of action. Generated records may contain private paths and task text.

## Knowledge Core: choose what is retained

The [alpha catalog](../knowledge-core/README.md) records occurrences separately from file bytes. Its default starting route is metadata-only.

```mermaid
flowchart TD
  S["Scan authorized metadata and record occurrences"]
  Q{"Is a separate content operation needed?"}
  M["Search metadata only"]
  H["Opt in to hash; pin the observed bytes"]
  E{"Explicit read and bytes still match?"}
  T["Extract; retain or index text only when selected"]
  X["Stop content operation; preserve the occurrence"]
  S --> Q
  Q -->|"no"| M
  Q -->|"yes"| H --> E
  E -->|"yes"| T
  E -->|"no"| X
```

Hashing and extraction require separate opt-in choices. Extraction needs an existing catalogued hash and rejects changed bytes. Content retention and indexing are separate choices, as is export of retained text. ZIP handling is member inventory only. This alpha does not infer relationships or synthesize knowledge.

## Knowledge Core: hand off and restore

The packaged snapshot uses SQLite, JSONL and XML representations with an internal manifest.

```mermaid
flowchart TD
  C["Catalog and approved export scope"]
  Q{"Is retained text allowed in this export?"}
  N["Export without retained text"]
  T["Include retained text only by explicit opt-in"]
  V{"Verify snapshot consistency and manifest"}
  F["Restore into a fresh database"]
  H["Hold the snapshot; investigate inconsistency"]
  C --> Q
  Q -->|"no"| N --> V
  Q -->|"yes"| T --> V
  V -->|"pass"| F
  V -->|"fail"| H
```

Verify the snapshot before attempting restoration and use a fresh target. The included checks do not prove historical authenticity, crash durability or multiwriter safety. A consistent restored database is not an independent attestation of its sources.

## Generic LLM Workspace Bootstrap: preserve and restore

The [bootstrap](../generic-llm-workspace/README.md) keeps intent, work evidence, and errors alongside task and state records. That is a different recovery scope from syncing a Todo board or restoring a Knowledge Core catalog.

```mermaid
flowchart TD
  accTitle: Recover a workspace without editing the original
  accDescr: Preserve an invalid workspace before repair. Verify the selected snapshot, restore only into a separate destination, then review it before any promotion.
  Q{"Is the current workspace valid?"}
  B["Back up a valid workspace"]
  P["Preserve the invalid bytes"]
  V{"Does the selected snapshot verify?"}
  H["Hold; keep the source and inspect the fault"]
  R["Restore into a separate destination"]
  I["Inspect restored records before promotion"]
  Q -->|"yes"| B --> V
  Q -->|"no"| P --> V
  V -->|"no"| H
  V -->|"yes"| R --> I
```

A valid workspace can follow the normal backup path. If the workspace is already invalid, preserve its bytes before attempting repair. Verify the snapshot, restore to a separate destination, and inspect the recovered records before promoting them. A byte-verified snapshot can faithfully restore a defect. The published [validation record](../generic-llm-workspace/VALIDATION.json) covers archive integrity and Python syntax; it does not report a runtime recovery test.
