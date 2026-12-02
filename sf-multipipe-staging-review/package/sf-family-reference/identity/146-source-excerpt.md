# Object identity

Sanitized derivative of a supplied secondary reconstruction, lines 146–213. This is secondary reconstruction, not independently verified primary authority.

```text
7. sf-ObjectID family
Source: DATE_WITHHELD.

The sf-ObjectID architecture is a location-independent object identification and description structure.

Its recovered components are:
sf-ObjectID
Location-independent object identification
sf-Bounds
64-byte structural preamble
Identity
Identification and compatibility

Class
Object classification

Relation / Holarchy
Structural relationships

Trust / Extension
Trust and extensibility



Recovered profiles
sf-OID-Core-4K

4 KiB




Industry-8K

8 KiB




Research-16K

16 KiB




Forensic-32K

32 KiB




Space-64K

64 KiB





The user-established constraints include:
- sf-Bounds occupies 64 bytes.
- Compatibility belongs under Identity.
- UUID length must be explicitly represented in identity metadata.
- UUID length mismatches trigger sf-Fail.
- Object identity must not depend upon storage location.
The complete binary layout and internal plane allocation remain unresolved in the retrieved material.
```
