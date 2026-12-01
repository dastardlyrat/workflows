# Local Library Checkout — System Intent

**Status:** `PROPOSED` example  
**Reference:** `REFERENCE_STACK.md`  
**View role:** purpose, identity, people, authority, and success

## SWSTACK-001 — Identity

Local Library Checkout `0.1` is a software-only circulation example for one local library.

## SWSTACK-002 — Intended outcome and non-goals

The intended outcome is a trustworthy local record of books, patrons, checkouts, returns, and current loans. Money, fines, identity verification, notifications, networking, and library-policy decisions are excluded.

## SWSTACK-003 — Source and status

The user approved a library checkout example. The detailed model is `PROPOSED`; structural test results are bounded demonstrations only.

## SWSTACK-004 — Responsible roles

The policy owner approves rules, librarians perform circulation, and an independent recovery administrator restores verified state. The software advises or enforces declared rules but does not invent authority.

## SWSTACK-005 — Users and recipients

Librarians are direct users. Patrons are affected parties. The policy owner reviews evidence. Version 0.1 has no remote or public recipient.

## SWSTACK-018 — Meaning of acceptance

Acceptance means authorized review plus passing deterministic implementation tests covering success, refusal, audit, atomicity, boundary, and recovery behavior. Document completeness alone is not acceptance.
