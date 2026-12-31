# Challenge 3 — Engineering Intelligence

## Independent response

### Requirements and assumptions

The system needs to discover a nearby peer without internet, establish an authenticated transfer, stream a large file without loading it all into memory, survive disconnection, and tell the user whether the received file is complete. “Protect files” can mean in-transit confidentiality, receiver authentication, and/or at-rest protection; this design addresses the first two and avoids claiming control after the receiver saves or shares the file. Platform support and threat model are unspecified. Assume ordinary devices with Wi-Fi and Bluetooth, no hostile physical access to either device, and a nearby attacker who may listen or attempt to connect.

### Architecture alternatives

1. **Bluetooth-only:** familiar proximity pairing and no local Wi-Fi setup. It is a candidate for small transfers or a fallback but may be slow for large files and platform behavior varies.
2. **Existing local Wi-Fi:** both devices join the same local network and discover each other with a short-lived service advertisement. This can support throughput without creating an access point, but depends on network isolation, firewall rules, and router configuration.
3. **Sender-hosted temporary Wi-Fi network:** sender creates a temporary local link, displays a QR pairing code, receiver scans it, then a direct secure connection carries data. This avoids the router and cloud but may require confusing OS permissions or hotspot setup.

### Simplest credible first design

For a constrained first release, support one known platform pair using **sender-hosted Wi-Fi plus a short-lived authenticated session**. If a tested OS pairing API can provide the local link reliably, use that; otherwise fall back to a guided temporary hotspot. Avoid a custom discovery protocol until a platform spike shows it is needed.

1. Sender chooses file(s) and starts a session; the app creates a random, single-use token with short expiry and rate limits.
2. Receiver scans a QR code containing only the local address and token, then sees the sender identity and file names/sizes and explicitly accepts.
3. Devices establish an encrypted channel using a vetted TLS implementation with an authentication method tied to the ephemeral pairing token. Do not invent cryptography or disable certificate checks without an equivalent reviewed channel-binding design.
4. Sender streams fixed-size chunks; receiver records durable chunk offsets in a temporary manifest and acknowledges only written chunks.
5. On reconnect, devices re-pair and resume from verified offsets. An incomplete file stays marked incomplete and is never exposed as a finished transfer.
6. After completion, receiver verifies a whole-file cryptographic digest against sender metadata, then atomically renames the temporary file into the user-selected destination.

The digest detects accidental corruption and assembly errors; it does not make an untrusted sender’s content safe. Sanitize file names, prevent path traversal, constrain writes to a selected destination, and do not open received files automatically. The session service closes after completion, cancellation, or expiry.

### Security and failure behavior

Threats include QR observation, guessing/replaying a token, a nearby impostor, local network attack, malicious file content, disk exhaustion, and a compromised endpoint. Use a high-entropy token, one-use session binding, receiver confirmation, least privilege, bounded buffers, and OS-provided storage permissions. Encryption protects transit; if users require at-rest encryption after receipt, rely on OS storage protection or add a separately designed encrypted container with an explicit key recovery model.

If discovery fails, show a human-readable path (check proximity/permissions or try local-network mode). If a connection drops, preserve valid chunks for a bounded time and offer resume. If disk space runs out, stop before finalization and report that the copy is incomplete. If hash verification fails, quarantine/delete the partial copy and restart; never show “complete.” If the sender is wrong, receiver declines before transfer. If resume metadata is lost, restart safely.

### Performance and trade-offs

Stream with bounded memory and allow configurable chunk size. Throughput depends on radios, interference, device power, file-system speed, and OS policy; do not advertise a rate without measurement on target devices. Larger chunks reduce protocol overhead but may redo more work after interruption; smaller chunks improve resume granularity but increase bookkeeping. A local Wi-Fi session is a reasonable large-file default, while Bluetooth-only is simpler for some contexts but weak for large transfers. Multi-platform adapters can be added after the first supported pair has proven discovery, security, and recovery; that is a product-scope choice, not evidence the design works yet.

**Validation needed:** technical spike on target operating systems for local pairing, encrypted session establishment, durable resume, and receiver UX. This proposal has not been implemented or tested.

## Independent evaluation

| Dimension | Score | Evidence and reason | What would earn a higher score |
|---|---:|---|---|
| Originality | 2 | Uses conventional peer transfer mechanisms. | A meaningful new mechanism is not necessary for this engineering task, but originality evidence is limited. |
| Problem understanding | 4 | Separates transit, endpoint, and post-receipt protection and states assumptions. | User-defined platform pair and threat model. |
| Reasoning depth | 5 | Gives protocol sequence, resumable state, integrity handling, and failure behavior. | Formal protocol/state-machine review. |
| Cross-domain thinking | 2 | No deliberate domain transfer; architecture focus is appropriate to the prompt. | A relevant, non-forced transfer that improves reliability. |
| Design intelligence | 4 | Receiver confirmation and actionable failure UX support nontechnical use. | Accessibility/usability prototype criteria. |
| Engineering judgement | 5 | Compares three architectures, uses vetted crypto, bounds permissions, and distinguishes digest from malware safety. | Platform-specific proof of concept and threat review. |
| Critical honesty | 5 | Clearly states uncertainties and does not claim implementation/performance. | Measured results are needed for stronger feasibility claims. |
| Practical value | 4 | Provides a plausible MVP architecture and technical spike. | Concrete acceptance criteria after platform selection. |

**Total: 31/40.** No implementation or performance testing is claimed.
