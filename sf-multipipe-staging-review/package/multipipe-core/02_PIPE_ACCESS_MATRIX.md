# Multi-pipe access: Windows ↔ Linux

## Status is capability- and environment-specific

| Route / path | Windows access | Linux access | Prototype status | Trust / caution |
|---|---|---|---|---|
| Local directory + manual ready marker | `C:\...`, `I:\...` if actually present | `/var/...`, `/srv/...`, `$XDG_RUNTIME_DIR/...` | **Implemented** on normal local paths; automated tests POSIX | ACLs and controlled writer ownership required |
| Existing SMB/CIFS shared mount | UNC `\\server\share\...` | Mounted SMB path, e.g. `/mnt/bridge/...` | **File adapter applies** when OS has mounted and authorized share; not network-tested | Share ACLs, locking and cache semantics must be validated |
| Existing NFS or other mounted share | Windows via separate NFS client if configured | Existing NFS path | **File adapter applies**, not network-tested | Atomicity/durability differs by filesystem |
| WSL interop filesystem | `\\wsl$\Distro\...` when available | `/mnt/c/...` or explicit mounted drive | **File adapter applies** to existing paths, not WSL-tested | Translation, uid/gid/ACL and DrvFs semantics need testing |
| POSIX Unix-domain socket | Not enabled by this build on Windows | Absolute `.sock` path via AF_UNIX | Implemented, **runtime test blocked by host EPERM** | Restrict containing directory and key |
| Windows named pipe | `\\.\pipe\Name` via AF_PIPE | No direct Linux endpoint | **Implemented API, NOT WINDOWS TESTED** | Win32 DACLs, session identity, remote pipe policy |
| Loopback TCP socket | `127.0.0.1:port` | `127.0.0.1:port` | **Implemented and Linux loopback-tested** | Key handshake only; no TLS, no public binding |
| Stdio byte stream | Binary `stdin/stdout` of supervised child | Binary `stdin/stdout` of supervised child | **Implemented and stream-tested** | Inherits spawning process/pipe security, no built-in peer auth |
| SSH + stdio or SFTP | Windows OpenSSH client/server, if installed | OpenSSH client/server, if installed | **Design-only adapter** | Host-key verification, scoped account, no ambient execution |
| HTTPS/mTLS | HTTPS client/server | HTTPS client/server | **Design-only adapter** | Full TLS verification, replay protection, key rotation |
| WinRM / PowerShell remoting | Native/PS remoting | PS/WinRM tools if configured | **Design-only adapter** | Remote command execution is a separate, high-privilege capability |
| Local FIFO/named pipe | PowerShell/Win32 APIs | `mkfifo` local FIFO | **Design-only adapter** | EOF, timeouts, readers, permissions, backpressure |

## Path resolution must be explicit

Operator-supplied `<OPERATOR_SPOOL_ROOT>` is a **Windows drive path statement**, not proof that a Linux container can reach it. The historical uploaded legacy spool README had `<HISTORICAL_SPOOL_ROOT>`, and legacy peer messaging referenced a separate `<HISTORICAL_PEER_ROOT>`. No path equivalence is established. Configure an authorized path mapping and verify identity, mount type, permissions, and the *correct protocol namespace* before a dry run.

Example configuration proposal (documentation only; no mounts are performed):

```json
{
  "root_alias": "peer-test-spool",
  "windows_example": "C:\\StageTest\\multipipe",
  "linux_example": "/mnt/peer-test/multipipe",
  "protocol": "staging.multipipe.lane/0.1",
  "scope": "isolated_candidate_only",
  "validated_mapping": false,
  "remote_mounted": false,
  "operator_approval": "pending"
}
```

## Multi-route control

- Route inventory is explicit; no auto-probing of unauthorized destinations.
- Prefer a local isolated spool for a first cross-OS trial because it preserves manual inspection.
- A route failure after any send attempt is **delivery unknown**, not definitely failed; never silently switch to SSH or a second pipe using the same packet.
- Use *new packet IDs with an explicit supersedes relation* only after assessing duplicate risk and obtaining permission.
- Stronger network transports require mutual endpoint verification, replay window, sequence/nonce handling, independent receipt and reconciliation.

## Authoritative technical references

- Python `multiprocessing.connection`: https://docs.python.org/3/library/multiprocessing.html#multiprocessing.connection.Listener
- Windows named pipe security: https://learn.microsoft.com/en-us/windows/win32/ipc/named-pipe-security-and-access-rights
- WSL interoperability: https://learn.microsoft.com/en-us/windows/wsl/filesystems
- Windows OpenSSH server: https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse
