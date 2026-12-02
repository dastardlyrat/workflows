# Failure and deviation

Sanitized derivative of a supplied secondary reconstruction, lines 44–61. This is secondary reconstruction, not independently verified primary authority.

```text
3. Failure and deviation family
The failure family is intended to enforce non-success rather than merely report that something has gone wrong.
Identifier	Recovered semantic contract
sf-Fail	Enforces non-success. Cannot independently authorize retry or recovery.
sf-Exception	Exceptional transfer of control. Not inherently an error or failure.
sf-Error	Identifies or records an erroneous condition.
sf-Warning	Permitted only when the condition is demonstrably nonfatal and remains conformant.

These detailed contracts were recorded in the historical safety registry draft registry. The naming convention is established; full integration of the individual contracts remains subject to review.

A critical recovered distinction:
exception != error
error     != failure
warning   != permission
failure   != recovery authorization


The architecture must not silently downgrade an unknown or erroneous state into a warning to permit continued operation.
```
