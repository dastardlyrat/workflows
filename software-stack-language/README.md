# Software Stack Language Example

This project generalizes the earlier Public Profile Manager stack into a reusable, software-only, human-readable specification method.

The project is an attached MAGE example. It is not MAGE Core canon and does not change the OSG-3 contract.

## Documents

- `docs/SOFTWARE_STACK_SPECIFICATION.md` defines the controlling language and nineteen required stack elements.
- `docs/AUTHORING_GUIDE.md` explains how a non-programmer can author a stack.
- `docs/VALIDATION_RULES.md` distinguishes structural, semantic, behavioral, and exact-recovery validation.
- `templates/` contains blank human-readable templates.
- `examples/library-checkout/` contains the approved neutral example.
- `tools/validate_stack_package.py` performs bounded structural validation without third-party packages.
- `tests/` contains deterministic tests for the validator and example package.

## Validate the example

From this project directory:

```powershell
python -B tools/validate_stack_package.py examples/library-checkout
python -B -m unittest discover -s tests -v
```

Passing these checks demonstrates document structure and declared coverage. It does not prove that an implementation exists or behaves correctly.

## Online copy

This public-repository copy is an example, not MAGE Core canon. The originating local project used a machine-specific MAGE reference attachment; that descriptor and local governance state are intentionally excluded. Passing structural validation demonstrates document coverage only, not implemented software behavior or behavioral equivalence.

No license is supplied with this example. Public visibility does not itself grant reuse rights.
