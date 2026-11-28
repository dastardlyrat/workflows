# Todo Workspace Local

**Local task records, source evidence, and explicit state history.**

Todo Workspace Local is a small Python workflow for maintaining task records
without confusing a checklist mark with implementation proof or permission to
act. It evaluates an ordered rule set, retains explicit state changes, checks
admitted source pins, synchronizes known Markdown checkboxes, and exports a
master list.

**Release:** `1.0.0-local.1`. Requires Python 3.11 or later and the Python
standard library. The shipped inputs are empty. The optional network/mailbox
component is excluded from this release.

## Download and install

Download the [release ZIP](https://github.com/dastardlyrat/workflows/raw/main/downloads/todo-workspace-1.0.0-local.1.zip) and
check its SHA-256 against the matching entry in
[download checksums](https://github.com/dastardlyrat/workflows/blob/main/downloads/SHA256SUMS). A checksum establishes byte
identity against that reference, not authorship or permission.

Extract into a new directory. Preserve any existing workspace; do not merge
over its task snapshot, source pins, registry, checkpoints, or boards.
For example, from the directory containing the downloaded ZIP:

```powershell
if (Test-Path -LiteralPath .\todo-workspace-local) {
    throw "Choose a new destination; an existing workspace must be preserved."
}
Expand-Archive -LiteralPath .\todo-workspace-1.0.0-local.1.zip -DestinationPath .\todo-workspace-local
Set-Location .\todo-workspace-local\Todo
```

The ZIP's root contains this guide and a `Todo/` directory. A repository checkout
can be used directly by entering `todo-workspace/Todo` instead.

## Test and start

Run the supplied tests before using a new copy:

```powershell
python -B -m unittest discover -s workspace-workflow-meta/tests -v
python -B workspace-workflow-meta/workflow.py init
python -B workspace-workflow-meta/workflow.py status
```

Fresh initialization should report zero tasks. It refuses to replace an
existing registry. Use the next unused task identifier when adding a record:

```powershell
python -B workspace-workflow-meta/workflow.py add GEN-001 "Review a synthetic example." --reason "Demonstration request."
python -B workspace-workflow-meta/workflow.py sync
python -B workspace-workflow-meta/workflow.py check
python -B workspace-workflow-meta/workflow.py report
python -B workspace-workflow-meta/workflow.py master
```

Those commands record a task and produce local reports; they do not execute
the described task. After you have reviewed its actual outcome, an explicit
state update can be recorded:

```powershell
python -B workspace-workflow-meta/workflow.py set GEN-001 done --reason "Record the reviewed outcome."
python -B workspace-workflow-meta/workflow.py sync
```

## Records and decisions

The supported states are `pending`, `done`, `deferred`, `blocked`, `review`,
`proposed`, `partial`, and `rejected`. Rules prioritize board identity conflicts,
missing or changed pinned sources, and uncertain origin before ordinary task
state decisions. A `done` state is a completion record, not proof that the
underlying work was implemented.

[`workflow.py`](Todo/workspace-workflow-meta/workflow.py) is the unchanged
implementation. The [workflow contract](Todo/workspace-workflow-meta/docs/WORKFLOW.md),
[rules](Todo/workspace-workflow-meta/rules/workflow-rules.json), and
[supplied tests](Todo/workspace-workflow-meta/tests/test_workflow.py) describe
its operating boundary.

Writes retain before/after checkpoint evidence, use a local write lock, and
refuse detected conflicting edits. Interrupted checkpoints block later workflow
writes pending recovery review. This does not provide automatic rollback,
distributed synchronization, or operating-system enforcement.

## Included and excluded

The release includes the workflow, its 16 supplied tests, rules, descriptor,
documentation, two blank boards, an empty task snapshot, and an empty source-pin
list. Source and test files are preserved byte for byte from the reviewed input;
the descriptor and documentation are adapted for this local-only release.

It excludes the optional network component, original scan configuration and
sanitization receipts, private intake records, prior messages, task histories,
generated state, and source documents. No credentials or certificates are
required for the local workflow.

Running the workflow creates local records. These can contain your task text,
source locators, absolute paths, and history. Keep generated registries,
checkpoints, reports, and master exports private unless separately reviewed.
The program does not anonymize records you later add.

## Validation and provenance

See [VALIDATION.json](VALIDATION.json) for the bounded Windows test results and
release checks. [MANIFEST.sha256](MANIFEST.sha256) covers the release files other
than itself. The ZIP and repository folder contain the same release files;
their SHA-256 records serve different purposes.

This is a local-only derivative of reusable workflow source with blank starter
data. The unchanged source and tests retain their existing text and notices;
no new authorship attribution is assigned. The original intake and source
mapping remain in a separate private record. A review of this release does not
establish that unrelated source packages are safe to share.

## License status

The supplied source package has no standalone license file or project-wide
license grant. This derivative assigns no new license. Existing notices, if
present in the retained files, remain applicable. Public availability alone
does not supply additional permissions.
