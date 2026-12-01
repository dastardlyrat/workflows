# Software Stack Validation Rules

**Status:** `PROPOSED`  
**Reference:** `SOFTWARE_STACK_SPECIFICATION.md`

## Validation levels

### Level 1 — Structural

Checks required files, metadata markers, required `SWSTACK` identifiers, crosswalk uniqueness, and unresolved template markers. This level is deterministic and implemented by the local validator.

### Level 2 — Semantic review

Authorized humans inspect whether the documents are internally coherent, sufficiently precise, and faithful to user intent. The local validator cannot prove this.

### Level 3 — Behavioral demonstration

An implementation is exercised against the acceptance evidence. Passing results support `DEMONSTRATED_IN_THIS_WORK` only for the recorded environment, inputs, and assertions.

### Level 4 — Operational acceptance

Authorized reviewers decide whether bounded evidence is sufficient for the intended environment. Test execution does not make this decision automatically.

### Level 5 — Exact recovery

Selected bytes, manifests, dependencies, build inputs, and environment descriptions are preserved and verified. Exact recovery is separate from behavioral equivalence.

## Structural validation rules

The validator requires:

1. all six package files;
2. UTF-8 readable text;
3. `Status`, `Reference`, and `View role` metadata in each supporting view;
4. all nineteen `SWSTACK` identifiers in the reference stack;
5. all nineteen identifiers exactly once as crosswalk rows;
6. the minimum identifiers assigned to each complementary view;
7. no unresolved `[REPLACE: ...]` template markers; and
8. no unsupported files substituted for the required filenames.

The validator does not infer headings, invent missing requirements, repair prose, resolve conflicts, or assert behavioral correctness.

## Failure reporting

Every failure includes the file and missing or conflicting marker. Invalid packages return a nonzero process status. The validator reads only the declared package directory and writes no package content.
