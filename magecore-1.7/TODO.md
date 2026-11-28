# MAGE Core TODO

## OSG-3 storage terminology questions

**Status:** `UNRESOLVED`  
**Source:** inherited technical terminology declaration; attribution details omitted.

- [ ] Is a **Byte ID** a stable logical identifier that remains the same when its byte is relocated, copied, or reconstructed, rather than a physical byte location?
- [ ] Is the separate air-gapped reconstruction data file/drive strictly read-only with respect to the source data file/drive, and if not, which direction(s) of transfer or reconstruction are permitted?

These questions concern the declared model in which arbitrary bytes have no conventional file table; map data resolves Byte IDs to locations; and an object is reconstructed from an ordered sequence of Byte IDs. They do not claim a deployed storage system or a complete integrity model.
