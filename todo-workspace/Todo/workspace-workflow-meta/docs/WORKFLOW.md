# Local workflow contract

The registry records local workflow state. Source status, task state, and
implementation evidence remain separate. A Todo item does not authorize its
execution; these are application-level checks, not an operating-system boundary.

`init` creates the registry from the input snapshot, source-pin list, and admitted
boards. `status` summarizes current decisions. `check` reports checkpoint,
snapshot, source, and board integrity gaps. `set` records an explicit state with
a reason. `add` admits a direct General or workflow task. `sync` aligns known
checklist markers and imports recognized checkbox edits. `report` writes local
decision reports. `master` exports Markdown and JSON after alignment checks.

Unknown or changed source content does not establish task completion. Source
locators are read only when explicitly present in the admitted local inputs.
The release starts with no tasks or source pins. Adding a local task records a
request; it does not run the described work.

Writes retain before/after checkpoint records and refuse detected concurrent
changes. An interrupted checkpoint blocks later workflow writes pending recovery
review. Checkpoints are evidence for review; automatic rollback is not provided.
Preserve originals and inspect an interrupted transaction before later writes.

Generated registries, checkpoints, reports, and master exports may contain task
text and absolute local locators. Review them separately before sharing. This
local-only release has no mailbox component or automatic snapshot acceptance.
