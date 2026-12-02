# SF-family architecture and recovered branch inventory

**Foundational interpretation:** the sf-family constrains an operation throughout construction → eligibility/admission → execution or blocked demonstration → failure containment → evidence → preservation and governed recovery. That is an architectural family, not a wrapper that can be inserted once after transport.

The 88-documentary-record registry groups into 11 reported branches:

| Branch | Count | Selected identifiers / scope | Boundary |
|---|---:|---|---|
| acquisition | 23 | `sf-QualifyBench`, `sf-EstablishSourceBoundary`, `sf-BoundedSourceRead`, `sf-DivertWrite`, `sf-AttestCoverage`, `sf-Transmigrate` | Protection before acquisition; four distinct storage-I/O contracts |
| codeless-stack | 15 | `sf-Codeless-Stack`, `sf-Identity`, `sf-Contract`, `sf-Evidence`, `sf-Recovery` | Rehydration/Spell Casting remains incompletely specified |
| encoding | 5 | `sf-BaseEditor`, `sf-NullEditor`, `sf-NullTranscribe`, `sf-CodePage16` | Typed null/whitespace encoding incomplete; units unresolved |
| evidence | 4 | `sf-Log`, `sf-Logger`, `sf-Logging`, `sf-Forensics-ValidateAndAttest` | Record, producer, lifecycle, attestation are distinct |
| failure | 4 | `sf-Fail`, `sf-Exception`, `sf-Error`, `sf-Warning` | Non-success ≠ exception ≠ error ≠ warning |
| functionality | 8 | `sf-Functionality`, `sf-Program-Access`, `SF DISPATCH`, result types | Competency demonstration must not perform target execution |
| historical-safe | 6 | `SAFE-DELETE`, `SAFE-OVERWRITE`, `SAFE-PURGE`, `SAFE-IGNORE`, `SAFE-IF-WHAT`, `sf-IfWhat` | Legacy names preserved; migration not admitted |
| identity | 7 | `sf-ObjectID`, `sf-Bounds`, 4K–64K named profiles | Object identity independent of location; binary layout incomplete |
| presentation | 3 | `sf-https-server`, `sf-text`, text admission boundary | Coordinates and presentation are not commands |
| recent-control-proposal | 7 | `sf-drop`, `sf-halt`, `sf-catch`, `sf-fallthrough`, `sf-fallback`, `sf-recovery`, `sf-copy` | Provisional mechanisms, not canonical aliases or runnable operations |
| recovery | 6 | `sf-Snapshot`, `sf-Backup`, `sf-Restore`, `sf-Reconstruct`, `sf-Recover`, `sf-RecoveryDrill` | Restore ends isolated and not admitted |

Additional source topics include the family constitution, terminology, chronology, provenance, migration crosswalk, provider hard wall and contradictions. Those are architectural constraints even when not registry branches.

## Four source-access contracts must remain separate

| Contract | Meaning | Important negative claim |
|---|---|---|
| `NO_STORAGE_IO` | No persistent-storage I/O by the function/delegates | Not equivalent to “read-only target” |
| `NO_TARGET_STORAGE_IO` | Zero target-storage I/O; independently trusted tools/destination may be used | Not equivalent to total absence of storage I/O |
| `BOUNDED_SOURCE_READ` | Explicit range/command-limited source access | Not unrestricted host read access |
| `EMERGENCY_COMPOSITE_IO` | Separately governed overlay/substitute/exception path | Not permission to fall through to original writes |

## Identity and encoding caution

The recovered `sf-Bounds` is a 64-byte structural preamble; identity compatibility and explicit UUID length are demanded, with mismatch triggering `sf-Fail` under the recovered profile. Upper null-block “4K” units and complete layouts remain unresolved. **Do not assign the multipipe's packet UUID, wire JSON or 64K payload cap to any sf-ObjectID field as if equivalent.**
