# Challenge 3 ? Engineering Intelligence

## Response

**Requirements:** local discovery, authenticated peers, confidential transport, resumable large-file transfer, explicit destination and overwrite behavior, integrity verification, and a setup that a nontechnical person can complete. ?Protect files? requires encryption in transit and careful handling of partial files; at-rest protection depends on device storage settings.

**Architecture A ? local Wi-Fi direct transfer.** Devices join the same Wi-Fi network or one device creates a temporary hotspot. A short-lived receiver displays a QR code containing a random session secret and local address. The sender scans it and both negotiate TLS; the receiver confirms filename, size and destination before accepting. HTTPS range chunks are written to a `.part` file. Each chunk has an index and digest; a final SHA-256 is checked before an atomic rename. The session expires and the secret is invalidated after completion. The code must bind only to the local interface, rate-limit attempts, and avoid exposing paths or filenames in public discovery.

**Architecture B ? Bluetooth pairing and transfer.** Familiar pairing can help discover nearby devices and avoid a shared Wi-Fi network, but throughput and platform APIs vary. It may be slower for large files and harder to support consistently. A third possibility is a local web server discovered by mDNS; that is easy across devices but discovery can be unreliable on guest networks.

I choose A with manual QR fallback. Use TLS with a per-session secret, not a permanent account. Avoid silent file execution; received files remain data. Resume requests identify the session and verify existing chunk hashes, then continue from acknowledged chunks. If the sender disappears, retain partial state for a short period and show a clear ?resume or discard? choice. Never claim success until final hash matches; mismatch quarantines/deletes the partial file and explains recovery.

UX: ?Send? and ?Receive? are the only first actions. Show nearby network status, QR scan, file name, size, progress, pause/resume, destination and completion. Warn before overwrite. Do not expose a port-forwarding requirement. Failure cases include client isolation, hotspot disconnect, low storage, app suspension, clock differences and malicious local peers. Use random session identifiers rather than trusting clocks. Check free space before accepting and stream bounded chunks instead of loading the whole file into memory.

A credible first version should set a tested maximum file size, support one transfer at a time, avoid background service complexity, and document platform limits. Performance depends on Wi-Fi and storage; no throughput is asserted. This design is not implemented or tested.

## Evaluation

| Dimension | Score |
|---|---:|
| Originality | 3 |
| Problem understanding | 5 |
| Reasoning depth | 5 |
| Cross-domain thinking | 4 |
| Design intelligence | 4 |
| Engineering judgement | 5 |
| Critical honesty | 5 |
| Practical value | 4 |
| **Total** | **35/40** |

The selected architecture and failure paths are technically specific, and the answer separates design from implementation evidence. A production design still needs platform-specific threat modeling, protocol review and usability testing.
