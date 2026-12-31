# Challenge 6 — The Impossible-to-Practical Challenge

## Independent response

“Self-repair” can mean detect a fault, restore a known-good state, repair configuration, change code, or redesign the software. These are different capabilities with different risks. A credible first version repairs known, bounded operational failures; it does not autonomously rewrite arbitrary software.

### Capability classes

1. **Currently achievable with bounded automation:** detect failed health checks; restart a process; roll back a failed update; restore a verified backup; clear a named disposable cache; disable a recently enabled feature flag; collect diagnostics. These actions restore service but do not necessarily fix the underlying bug.
2. **Technically difficult:** infer an unfamiliar fault from partial logs; select among repair procedures; adapt across versions; verify that data and dependent services remain correct. This requires reliable signals, version-aware runbooks, invariant checks, and careful staged deployment.
3. **Speculative:** independently redesign and deploy arbitrary code while guaranteeing the result is correct, secure, and aligned with user intent. The system cannot infer every hidden dependency or downstream consequence from telemetry alone.

### Realistic first version

Build for one application and a small catalogue of known failure classes.

- A **watchdog** observes explicit health signals and versions, with backoff to prevent restart loops.
- A **classifier** maps known signals to signed, versioned runbooks. Unknown conditions are diagnostic-only.
- A **policy gate** checks preconditions, blast radius, and reversibility. Each runbook uses least privilege and is idempotent where possible.
- A **repair runner** can restart a service, roll back a recent update, restore configuration, or clear a specifically declared disposable cache. It cannot modify source code or user data.
- A **verification gate** checks service health and data invariants after action. If checks fail, it stops retries and attempts a tested rollback; if rollback cannot be verified, it isolates the service and alerts an operator.
- An **audit trail** records trigger, evidence, action, policy, outcome, and rollback without collecting unnecessary personal data.

### Human approval, safety, and recovery

Require human approval for deleting or transforming user data, irreversible migrations, changing access permissions or security/network policy, modifying source code, spending money, or actions with cross-user impact. Approval should state the expected effect and available recovery path.

Use staged deployment: observe-only, operator-confirmed repair, then automatic repair for reversible operations. Operators need a way to disable a runbook. Test restoration before relying on backups. If repair and rollback both fail, preserve diagnostics and enter a safe degraded state; do not loop indefinitely. User-facing status must distinguish “service restarted” from “root cause fixed.”

### Measurement

For each failure class, measure a baseline from known incidents: time to detect, time to restore, recurrence, false-trigger rate, and user impact. Only then set a target based on the service requirement and responsible operator’s acceptable risk. If there are too few comparable incidents, treat the first rollout as evidence gathering and state that numeric criteria are provisional. Failure conditions include false repairs, repeated loops, data invariant violations, or slower recovery than the manual path.

The useful v1 is controlled recovery from known failures, not unrestricted AI agency. No system has been implemented or tested here.

## Independent evaluation

| Dimension | Score | Evidence and reason | What would earn a higher score |
|---|---:|---|---|
| Originality | 3 | The design uses established runbook automation, though the scope boundary is clear. | A different repair mechanism with demonstrated value. |
| Problem understanding | 5 | Decomposes “repair” into detection, rollback, configuration, code change, and redesign. | A specific system’s failure requirements. |
| Reasoning depth | 5 | Defines a bounded architecture, unknown-case handling, verification, and recovery. | Explicit state-machine analysis and fault injection evidence. |
| Cross-domain thinking | 2 | Does not force a distant analogy into an engineering task. | A useful transfer that improves reliability. |
| Design intelligence | 4 | Approval is risk-specific; status distinguishes restoration from root-cause repair. | Usability evidence for operator/user controls. |
| Engineering judgement | 5 | Uses least privilege, runbooks, idempotence, verification, staged rollout, and rollback. | Implementation and operational testing. |
| Critical honesty | 5 | Separates achievable automation from speculative autonomous code repair. | Empirical performance evidence. |
| Practical value | 4 | Gives rollout stages and baseline measures with cautious criteria. | A chosen system and requirement-derived thresholds. |

**Total: 33/40.** Proposed architecture only; no test result is claimed.
