# Challenge 3 — Engineering Intelligence

## Original prompt

Design a local file-transfer system for two devices. It must work without internet access, support large files, be usable by non-technical people, protect transferred files, handle interrupted transfers, and run on ordinary consumer hardware. Constraints: no cloud storage, no mandatory account creation, limited development resources, and avoid unnecessary complexity. Explain requirements, network discovery, transfer protocol, security architecture, interruption/recovery, integrity verification, UX, failure scenarios, performance considerations, and trade-offs between at least two alternative architectures. Select the simplest credible design and explain why. Do not claim that the architecture has been implemented or tested.

## Response

**Claim-ladder status:** **Architecture proposal.** Nothing described below has been implemented, benchmarked, security-reviewed, or tested on physical devices.

### 1. Fundamental Requirements & Boundaries

- **Required outcomes:** peer-to-peer transfer over a local link with zero internet, streaming support for multi-GB files (no full-file RAM buffering), resumability across Wi-Fi drops/sleep, end-to-end confidentiality + integrity **in transit**, clear non-technical UX, atomic completion (never leave corrupt half-files under the final name), zero cloud/accounts.
- **Explicit non-goals (keep scope small):** no multi-device broadcast mesh, no background cloud relay, no DRM/encrypted archive format at rest (at-rest protection follows the device OS encryption), no automatic execution of received files, no permanent trust directory.

### 2. Three Viable Architectures Compared

| Criterion | A. Ephemeral HTTPS over Local Wi-Fi + QR Pairing (with Short-Code Fallback) | B. Direct Bluetooth (Classic/BLE) | C. Cross-Platform WebRTC DataChannel (Local Signaling) |
|---|---|---|---|
| **No-internet works?** | Yes on shared LAN or ad-hoc hotspot (note: guest Wi-Fi client isolation blocks LAN) | Yes without router | Yes locally, but still needs local signaling/ICE host candidates |
| **Large-file speed** | High relative to Bluetooth (limited by local Wi-Fi link & disk I/O; unmeasured) | Low/inconsistent for multi-GB files across consumer OSes | High, similar to A |
| **Discovery & setup** | Receiver binds ephemeral local socket; QR carries IP:port + short-lived key/cert fingerprint | OS pairing dialogs vary sharply across Windows/macOS/Android/iOS | Needs QR/manual SDP exchange or local HTTP signaling anyway |
| **Security simplicity** | Standard TLS 1.3 with pinned ephemeral self-signed cert + one-time session secret | Relies on OS Bluetooth pairing model (harder to verify consistently in app code) | DTLS/SRTP + complex ICE/SDP parsing stack |
| **Dev & maintenance cost** | **Lowest** — reuses standard OS TCP/TLS/HTTP libraries | Medium-high (fragmented Bluetooth stacks, permission hurdles) | High (large native WebRTC dependency, harder debugging) |
| **Interrupt recovery** | Simple HTTP byte-range / chunked protocol over `.part` state file | Often opaque/restarts on OS disconnect | Must still build custom chunking/resume atop SCTP |

**Selected simplest credible architecture: Option A** (ephemeral local HTTPS server on the Receiver, QR-based key/address exchange, short human-typeable fallback code for camera-less desktops), keeping **Option B** only as a future fallback evaluation if target devices frequently lack shared Wi-Fi/hotspot capability. Avoid Option C: WebRTC adds large dependency and debugging overhead when both devices are already on the same local link.

### 3. Detailed Design (Option A)

#### Network Discovery
1. **Primary path (same Wi-Fi / LAN):** Receiver picks an ephemeral free TCP port, enumerates non-loopback private IPv4/IPv6 interfaces (preferring active Wi-Fi/Ethernet, excluding VPN tunnels where detectable), and renders a **QR code** encoding: protocol version, candidate local IP(s), port, ephemeral session ID, and SHA-256 fingerprint of a freshly generated self-signed TLS certificate + one-time bearer token.
2. **No-router fallback:** If no LAN exists or the router enforces **client isolation**, guide the user in one plain screen to turn on either device's built-in Wi-Fi hotspot (no mobile data needed) and re-display the QR. No custom Wi-Fi Direct driver work in v1.
3. **No-camera fallback:** Display a short local URL + 6-digit one-time pairing code (rate-limited, 2-minute TTL, locked out after 5 wrong guesses) — only shown when the user clicks *"No camera?"*.

#### Security Architecture & Compact Threat Model
- **Assets:** file contents, filenames/metadata, receiver disk integrity, user consent.
- **Threats modeled:**
  1. *Passive eavesdropper on shared cafe/office Wi-Fi:* defeated by **TLS 1.3** using the receiver's ephemeral keypair.
  2. *Active MITM / spoofed receiver:* defeated by **certificate fingerprint pinning** carried out-of-band via the QR (or PAKE/SPAKE2-derived key when using the manual 6-digit fallback code so a weak code cannot be brute-forced offline).
  3. *Unauthorized local peer probing the port:* server binds only to the active private interface (never `0.0.0.0` blindly when avoidable), rejects missing/invalid session tokens, enforces strict 1-active-session concurrency, auto-expires after idle timeout, and terminates immediately upon transfer completion or cancel.
  4. *Malicious path traversal or zip-bomb/disk-fill:* receiver **strips directory components** from sender-supplied filenames (sanitizes against `..`, control chars, reserved OS names like `CON`/`NUL`), rejects files exceeding free-space reserve check, never auto-opens received files, and asks explicit user confirmation (**"Accept `report.pdf` (1.4 GB) from Alex's phone?"**) before allocating disk.
  5. *Overwrite accident:* default to safe suffix (`report (2).pdf`); require explicit confirmation to overwrite.

#### Transfer Protocol
- Single **HTTPS** connection using **chunked range uploads** (e.g., 4 MiB fixed chunks — provisional until consumer hardware benchmarking; small enough to resume fast, large enough to amortize HTTP framing).
- **Framing:** `PUT /sessions/{sid}/chunks/{index}` carrying raw bytes + `X-Chunk-SHA256` header; Receiver writes to pre-allocated or append-safe `<temp>.part` inside the target directory (same filesystem so final rename is atomic), verifies chunk SHA-256, persists the bitmap/manifest in a tiny companion `<temp>.state.json` via atomic write-temp + fsync + replace, and returns ACK only after durable flush.
- Keep **one in-flight transfer** in v1 (avoids disk thrash and memory spikes on low-end phones).

#### Interruption & Recovery
- **Session resume:** Manifest records `session_id`, sanitized filename, total byte length, chunk size, expected final SHA-256 (sent at start and re-checked at end), and verified chunk indices.
- On drop/sleep/app restart: Sender reconnects using the same live session token (or re-scans a resume QR showing the receiver's persisted `session_id`). Receiver replies with its verified-chunk bitset; Sender transmits *only* missing chunks.
- **Safety guard on resume:** verify `total_size`, `expected_final_sha256`, and file mtime/sender-side content match before resuming so a silently swapped source file cannot be stitched into an old `.part`.
- **Orphan cleanup:** canceled transfers delete `.part` + `.state.json` after confirming; abandoned partials auto-expire after a configurable window (e.g., 24 h) so disks don't silently fill.

#### Integrity Verification (Two-Tier)
1. **Per-chunk SHA-256** catches transient corruption or malformed chunk retries immediately without restarting a multi-GB transfer.
2. **Whole-file SHA-256** computed incrementally while finalizing (or streamed alongside writes) is compared against the sender's whole-file SHA-256. **Only on exact match** does Receiver `fsync` and perform an **atomic rename** from `.part` to final filename. On mismatch: final path is untouched, `.state.json` marks offending chunk(s) for re-request or prompts safe discard.

#### Non-Technical User Experience
- **Landing screen:** two unmistakable buttons — **Send** and **Receive**. Zero accounts, zero settings screens, zero IP addresses on the main path.
- **Visual pairing:** show human-readable device label + short visual safety emoji/word fingerprint if manual code is used, clear filename + size + destination folder before Accept.
- **Honest progress & recovery:** show bytes transferred, speed, simple *Pause / Resume / Cancel*, plain-language error messages (*"Wi-Fi paused — waiting to continue safely"* instead of `ECONNRESET`), and a clear *"Saved & verified"* state with *Show in folder* (never auto-launch).
- **Accessibility:** keyboard-navigable controls, screen-reader labels on status/progress, high contrast, no color-only success/error states.

### 4. Failure Scenarios & Recovery Matrix

| Failure | Detection | Retained State | Recovery | Data-Loss Risk |
|---|---|---|---|---|
| Wi-Fi drop / phone sleep | Socket timeout / heartbeat loss | Verified chunks in `.part` + `.state.json` | Auto-retry with backoff; prompt resume QR if IP changed | None (source untouched; destination not finalized) |
| Guest Wi-Fi client isolation | Sender cannot reach candidate IP within short timeout | None yet | Plain-language prompt offering built-in hotspot toggle | None |
| Receiver disk full mid-transfer | Pre-check fails or `ENOSPC` on write | Existing verified chunks | Pause cleanly; ask user to free space or cancel & delete `.part` | None for existing files |
| Final SHA-256 mismatch | Post-transfer digest != sender digest | Corrupt `.part` quarantined | Keep final path untouched; offer chunk re-verify or clean discard | None to final path |
| Sender swaps source file before resume | Sender hash/metadata differs from manifest | Old `.part` | Refuse mixed stitch; offer restart as a new transfer | Prevents silent corruption |
| App crash mid-manifest write | Truncated `.state.json` on restart | `.part` file intact | Atomic write-replace prevents corruption; fallback re-hashes existing `.part` chunks | None |

### 5. Performance Considerations
- Stream directly disk → TLS socket → disk with bounded small buffers (~1–4 MiB), avoiding RAM bloat on 4 GB phones/laptops.
- Use streaming SHA-256 in the OS crypto stack (hardware-accelerated on most modern CPUs) so verification overlaps I/O instead of adding a full extra read pass where possible.
- Avoid per-chunk `fsync` overhead hurting slow SD/eMMC storage if benchmarks show bottlenecking; tune checkpoint batching (e.g., flush every N chunks) **only after measuring** real devices — never trade away crash safety silently.
- Pre-run a **hardest-uncertainty proof of concept** before full UI work: *local Wi-Fi discoverability + TLS cert pinning + OS background/sleep survival across the exact target OS pair* (since Android/iOS background limits and Windows Firewall prompts typically kill v1 local-transfer projects before protocol bugs do).

### 6. Open Validation Needed
Before calling anything beyond an *architecture proposal*: build a minimal CLI spike, threat-model the PAKE manual-code fallback with a security reviewer, test client-isolation/firewall prompts on real home/campus/hotel routers, inject mid-chunk kills and disk-full errors, and verify large-file throughput + usability with non-technical participants (including assistive-tech users).

## Evaluation

| Dimension | Score | Response Evidence |
|---|---:|---|
| Originality | 3 | Sound, disciplined engineering architecture (ephemeral HTTPS + QR cert pinning + chunked resume); intentionally avoids exotic unverified protocols. |
| Problem understanding | 5 | Separates in-transit vs. at-rest protection, non-goals, router isolation, and OS background limits. |
| Reasoning depth | 5 | Detailed end-to-end protocol: discovery, TLS+PAKE threat model, `.part` + atomic `.state.json`, resume-swap guard, two-tier SHA-256, and failure matrix. |
| Cross-domain thinking | 3 | Draws naturally on distributed-systems/security hygiene (atomic rename, pinned cert, PAKE), without forcing an unrelated domain analogy. |
| Design intelligence | 4 | Simple Send/Receive UX, plain-language errors, safe overwrite defaults, and accessibility notes; untested with real users. |
| Engineering judgement | 5 | Compares 3 concrete architectures, picks the simplest credible one, names the real hardest technical uncertainty (OS firewall/background limits), and defers tuning until measured. |
| Critical honesty | 5 | Opens with explicit claim-ladder status (**architecture proposal**), labels chunk size provisional, and avoids claiming speed or security without testing. |
| Practical value | 4 | Actionable spec and narrowest spike-first build path; actual prototype/benchmark remains unbuilt. |
| **Total** | **34/40** | |
