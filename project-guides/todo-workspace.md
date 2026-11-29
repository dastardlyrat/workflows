# Todo Workspace Local: the checkbox drift lab

[Workflows home](../README.md) · [All project guides](README.md) · [Release README](../todo-workspace/README.md)

**Can the registry say `done` while the board still shows an empty box?** Yes. This lab creates that mismatch on purpose, reads the evidence, and then brings the board back into alignment. The only task is fictional. Nothing in the workflow performs the work described in a task.

> Use a fresh, disposable copy of the package. Start from the [release README](../todo-workspace/README.md) for ZIP verification and extraction. Do not run this against a workspace that holds real tasks or source pins.

## Which record answers which question?

| Question | Record |
| --- | --- |
| What does a person see on the board? | `GENERAL_TODO.md` |
| What state was recorded, and why? | `workspace-workflow-meta/state/registry.json`, especially the task's `history` |
| Why did the rule engine give this result? | `check` output: `decision`, `rule`, and `facts` for the task |
| What actually changed during a write? | `workspace-workflow-meta/state/checkpoints/<id>/transaction.json` and the referenced before/after files |
| Which registry generation did someone export? | `MASTER_TODO.json`: `registry_generation` and `registry_sha256` |

These are paths relative to the disposable `Todo/` folder. The registry, checkpoints, and exports are generated locally and are not in the download.

## 1. Make a task, then leave the board behind

From the disposable `Todo/` folder:

```powershell
python -B workspace-workflow-meta/workflow.py init
python -B workspace-workflow-meta/workflow.py add GEN-001 "Review a fictional index card." --reason "Checkbox drift lab."
python -B workspace-workflow-meta/workflow.py check
python -B workspace-workflow-meta/workflow.py set GEN-001 done --reason "The fictional review is complete."
python -B workspace-workflow-meta/workflow.py check
$LASTEXITCODE
```

After the first check, look for `pending` and `candidate-work` (rule `R12`). After `set`, the state is `done` and the decision is `completed-record` (rule `R05`), but the board is still unchecked. The last check reports `unsynchronized_checkbox: true` and exits `1`. The checkpoint ID returned by `set` identifies the registry write. It does not certify that anyone reviewed an actual index card.

## 2. Ask for an export too early

```powershell
python -B workspace-workflow-meta/workflow.py master
$LASTEXITCODE
```

An exit code of `2` is expected in this step: the master export refuses to run while the board is out of alignment. On a fresh copy there is no master file yet. In a working copy, an older file can still be present after a refusal, so do not mistake its existence for a fresh export.

## 3. Reconcile, check, then export

```powershell
python -B workspace-workflow-meta/workflow.py sync
python -B workspace-workflow-meta/workflow.py check
$LASTEXITCODE
```

Continue only if the check now exits `0`. For this lab, `sync` should list `GEN-001` under `updated`, with no imported checkbox edits. Find the checked row in the board and compare it with the explicit state change and its reason in the registry. Then produce fresh views:

```powershell
python -B workspace-workflow-meta/workflow.py report
python -B workspace-workflow-meta/workflow.py master
```

The local report lives at `workspace-workflow-meta/output/EXPERT_REPORT.md`. The master Markdown and JSON are written beside `GENERAL_TODO.md`. Take a look at the rule in the report and the generation in the JSON before comparing them with any older copy.

## When to pause instead of syncing

| What the check reports | What to do |
| --- | --- |
| Checkbox drift only, and you know which change you just made | Inspect both records, then sync and recheck as above. Recognized manual checkbox edits can also be imported by `sync`; treat it as a write. |
| Missing or duplicate marker | Keep the registry and board, and inspect the task identity before trying to align them. |
| Missing or changed pinned source | Preserve the original pin and review the locator or changed bytes. A board checkmark cannot settle a source question. |
| Changed input snapshot or interrupted checkpoint | Stop writes and preserve the workspace for recovery review. Do not reinitialize over it or assume an automatic rollback. |

The optional mailbox and network component is not included. Generated records may contain real task text or absolute paths if you use other inputs; review those records separately before sharing.

[Workflow contract](../todo-workspace/Todo/workspace-workflow-meta/docs/WORKFLOW.md) · [Rule order](../todo-workspace/Todo/workspace-workflow-meta/rules/workflow-rules.json) · [Released validation](../todo-workspace/VALIDATION.json) · [Release integrity list](../todo-workspace/MANIFEST.sha256)

This checkout-side lab is a synthetic example derived from the CLI and rule definitions. The packaged files, download, and published checksums are unchanged.
