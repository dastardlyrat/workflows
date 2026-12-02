# Isolated multi-pipe staging prototype

Candidate reference implementation for local file spool, framed streams and local IPC. Use isolated disposable test lanes only. No automatic transmission or downstream authority is granted. The staging wire schema is `staging.multipipe.envelope/0.1`; markers use `staging.multipipe.lane/0.1` and `staging.multipipe.ready/0.1`. The renamed namespace is intentionally incompatible with original wire identifiers; no bridge is supplied.

Run the isolated suite from this directory: `python -m unittest discover -s tests -v`. Example identities in tests are synthetic. Test authentication keys are fixtures only, not deployment credentials. Windows and cross-host transports still require real authorized trials. Historical evidence archives are withheld. See the root staging verification and hard-wall ledger before any further work.
