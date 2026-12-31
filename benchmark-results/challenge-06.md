# Challenge 6 — The Impossible-to-Practical Challenge

## Independent response

“Repair itself” could mean detecting a fault, restoring a known-good state, correcting configuration, changing code, or changing the design to prevent recurrence. Those vary sharply in risk. A credible first system should repair **known, bounded operational failures**, not autonomously rewrite arbitrary software.

### Capability boundary

- **Currently achievable:** detect a failed service or health check; restart a process; clear a known disposable cache; roll back a failed update; restore a verified backup; disable a recently enabled feature flag; collect a diagnostic bundle. These are deterministic runbook actions, not proof that the underlying bug is fixed.
- **Technically difficult:** infer an unfamiliar cause from logs, choose among runbooks, adapt repairs across versions, and confirm that a repair did not damage data. Requires reliable telemetry, environment models, safe rollback, and extensive testing.
- **Speculative:** independently redesign and deploy arbitrary code while guaranteeing correctness and safety. The system cannot generally know all user intent, hidden dependencies, or downstream effects from logs alone.

### Realistic v1 architecture

1. **Watchdog** observes explicit health signals and versions, with rate limits to prevent restart loops.
2. **Fault classifier** maps a signal to a small, signed catalogue of known failure classes. Unknown cases are diagnostic-only.
3. **Policy engine** checks preconditions and risk tier. Repairs run with least privilege in a sandbox or constrained service account.
4. **Repair runner** executes an idempotent runbook: restart, rollback, restore configuration, or clear an explicitly disposable cache. Data migration and user-created content are out of scope.
5. **Verification gate** repeats health checks and checks invariants. If not healthy, stop and restore the prior known-good state where safe; otherwise isolate the service and notify a human.
6. **Audit log** records trigger, evidence, action, actor/policy, result, and rollback. Protect logs from tampering and avoid unnecessary personal data.

### Approval boundaries and recovery

Automatic approval is limited to reversible, pre-authorised operations with bounded blast radius. Require human approval for deleting or transforming user data, changing permissions, modifying source code, changing network/security policy, applying irreversible migrations, spending money, or actions that could affect other users. “Approval” must describe the expected effect and rollback path, not be a vague dialog.

On failed repair: stop retries, preserve diagnostics, roll back if a tested safe rollback exists, and surface a plain-language recovery choice. If both repair and rollback fail, enter a safe degraded state rather than repeatedly trying. An operator can disable a runbook globally. Simulate failures and test restore procedures before enabling automatic actions; never claim that a backup is recoverable until restoration has been exercised.

### First version and trade-offs

Start with one application, three known failure classes, and a staged rollout: observe-only → operator-confirmed repair → automatic repair for reversible actions. Measure detection accuracy, false repair rate, time to recovery, rollback success, and user impact. The main risk is that a misclassified symptom triggers the wrong repair; thresholds and rollback reduce but do not remove it. More autonomy is not inherently more reliable. The initial meaningful value is fast recovery from known faults, not general self-healing intelligence.

## Independent evaluation

| Dimension | Score | Evidence and reason | What would earn a higher score |
|---|---:|---|---|
| Originality | 3 | Sensible decomposition, though watchdog/runbook systems are established. | Novel useful mechanism beyond controlled automation. |
| Problem understanding | 5 | Breaks “repair” into detection, recovery, code change, and redesign. | A specific target system and requirements. |
| Reasoning depth | 5 | Defines staged policy, verification, rollback, and unknown-fault behavior. | Detailed state transitions and threat analysis. |
| Cross-domain thinking | 2 | No substantial domain transfer. | A relevant safety or fault-tolerance mechanism transfer. |
| Design intelligence | 4 | Human approval is risk-specific and explains recovery choices. | User research on understandable repair explanations. |
| Engineering judgement | 5 | Least privilege, idempotency, bounded runbooks, staged rollout, and auditability. | System-specific architecture and tested safeguards. |
| Critical honesty | 5 | Separates known operations from speculative arbitrary repair. | No higher score without evidence from an implementation. |
| Practical value | 4 | Gives a bounded first version and measurable rollout criteria. | Concrete runbook example and acceptance thresholds. |

**Total: 33/40.** Architecture is proposed, not implemented or validated.
