# Challenge 3 — Engineering Intelligence

## Independent response

### Requirements and threat model

The system must move a chosen file between two nearby consumer devices without internet, preserve confidentiality against nearby passive observers, detect corruption, and resume after interruption. “Protect transferred files” is ambiguous: this design protects in transit and limits accidental exposure at the receiver; it cannot protect a file after an authorised recipient saves or shares it. Device OS, supported platforms, and adversary capabilities are unspecified.

### Architectures considered

**A. Local Wi-Fi direct transfer.** One device creates a temporary local network or uses an existing local network; the other joins through a short pairing code. Transfer occurs over an authenticated encrypted connection. Good throughput and familiar file streaming, but hotspot setup and OS permissions vary, and a malicious nearby device could attempt to join.

**B. Bluetooth-only transfer.** Pair devices, then send chunks through the Bluetooth stack. Discovery may feel familiar and no Wi-Fi setup is needed, but large-file throughput is likely less attractive and OS constraints differ. It is a credible fallback, not the preferred large-file path.

**C. Local web session over a temporary access point.** Sender starts a short-lived service, displays a QR code with address and one-time secret; receiver scans it and uploads/downloads through an encrypted browser connection. Cross-platform and no app/account is attractive, but browser permissions, TLS on local addresses, firewall behavior, and “same network” confusion complicate a polished product.

### Simplest credible design

For a limited-resource first version, choose **A**, with a browser or small native client only after platform constraints are verified. The sender creates a temporary local Wi-Fi network when possible; both devices display/scan a one-time QR pairing token. The sender shows the intended receiver’s short identity confirmation, and the receiver explicitly accepts the file name, size, and sender. A single TLS session uses an ephemeral session key established with a reviewed authenticated key exchange; do not invent cryptography. Pairing token is random, single-use, short-lived, and rate-limited. No account or cloud component exists.

Transfer protocol: negotiate file metadata and chunk size; send numbered chunks with offsets; receiver writes to a temporary file, acknowledges durable chunk ranges, and atomically renames only after full verification. Persist a local resume manifest keyed to file identity and session; retain it for a bounded period and offer “resume” only after re-pairing. Never trust a filename as a path. Sanitize names and write within an app-controlled destination.

Integrity: calculate a cryptographic digest (for example SHA-256) over the completed file and compare against the sender’s advertised digest. The authenticated channel prevents an on-path attacker from silently substituting metadata during the session; the digest detects corruption and incomplete assembly, not malicious sender intent.

### UX, failure, and performance

Flow: “Send” → choose file(s) → show QR → receiver scans, sees sender/file details, accepts → progress, pause/resume, completion. State plainly when a device is not discoverable. Provide cancel and safe cleanup of partial data. Large files stream in bounded buffers rather than loading into memory. Throughput depends on radio, device, file system, and interference; benchmark on ordinary target devices before setting claims.

Failures: Wi-Fi permission denied (explain and offer supported fallback); devices cannot join local network (guided troubleshooting); connection drops (keep verified chunks, resume after fresh pairing); disk full (stop before final rename and preserve recoverable state); receiver storage revoked (explain, do not claim success); wrong recipient (require receiver confirmation); stale partial transfer (expire and tell user before deletion). Security risks include weak pairing secrets, QR shoulder-surfing, local network attack surface, malicious files, and OS-level compromise. Keep the listening service short-lived and least-privileged; do not automatically open received files.

**Trade-off:** Wi-Fi offers a plausible large-file route but creates setup variability. A polished multi-platform product may need distinct transport adapters; the first version should support one platform pair and prove discovery, recovery, and security behavior before broad claims. No implementation or test has occurred.

## Independent evaluation

| Dimension | Score | Evidence and reason | What would earn a higher score |
|---|---:|---|---|
| Originality | 2 | The design is a conventional local-transfer architecture. | A genuinely different interaction or transport mechanism. |
| Problem understanding | 4 | Identifies ambiguous protection and real consumer constraints. | Explicit platform and threat-model choices from user requirements. |
| Reasoning depth | 4 | Covers chunking, acknowledgements, atomic rename, resume, and failure states. | Formal protocol state machine and edge-case analysis. |
| Cross-domain thinking | 2 | Little meaningful cross-domain transfer is relevant or attempted. | A mechanism transfer that improves the constrained system. |
| Design intelligence | 4 | Gives an explicit flow, receiver confirmation, and failure feedback. | Accessibility and usability validation details. |
| Engineering judgement | 5 | Compares alternatives, avoids custom crypto, and treats resume/integrity/security distinctly. | Platform-specific feasibility evidence and measured performance. |
| Critical honesty | 5 | States limits and avoids claims of implementation or testing. | Not much higher without actual verification. |
| Practical value | 4 | Provides an implementable baseline and staged scope. | Concrete MVP acceptance criteria and prototype plan. |

**Total: 30/40.** This is a design proposal, not a validated product.
