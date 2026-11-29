# Scaffold: declare the document index

| Layer | Purpose in this example | Review before handing off |
| --- | --- | --- |
| Basement | Use a pinned v1.0 compiler and disposable output directory. Keep the input snapshot and results separate. | No external services, source discovery, or shared workspace writes are part of the sample. |
| Ground floor | The [project declaration](PROJECT.json) names owners, contracts, accepted decisions, a quarantined decision, and test obligations. | Each resource and unit has one owner. The remote-discovery decision remains quarantined. |
| Delivery floors | Foundation groups the inventory record. Evidence groups report and review. | Floors group outputs; phase and unit dependencies, not floor order, determine sequencing. |

Rows in the declaration are intentionally out of order. The compiler must derive the dependency order instead of inheriting the file order. The owner and decision records are fictional model inputs. They confer no runtime authority.

[Example home](../README.md) · [Shadow review](../200_SHADOW/README.md)
