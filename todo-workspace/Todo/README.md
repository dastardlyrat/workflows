# Todo Workspace Local

This is the runnable workspace directory. Read the [release guide](../README.md)
before initialization. Python 3.11 or later is required; the implementation uses
only the standard library.

The task snapshot and source-pin list are empty. No registry, checkpoints,
reports, master exports, network transport, or personal task data are bundled.

From this directory, run the supplied workflow tests:

```powershell
python -B -m unittest discover -s workspace-workflow-meta/tests -v
```

For a new workspace, initialize and inspect the empty registry:

```powershell
python -B workspace-workflow-meta/workflow.py init
python -B workspace-workflow-meta/workflow.py status
```

Initialization refuses to overwrite an existing registry. Preserve existing
workspaces and migrate reviewed records deliberately. A task record does not
authorize task execution. Generated working records can contain your paths and
task text; keep them private unless separately reviewed.
