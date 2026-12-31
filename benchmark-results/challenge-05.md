# Challenge 5 — Root-Cause Problem Solving

## Independent response

### Assumptions in the prompt

“Regularly miss deadlines” assumes dates and scope are comparable and that lateness is measured consistently. Management’s “not working hard enough” is a proposed explanation, not evidence. Existing task software, meetings, deadlines, reviews, and reports show that coordination tools exist; they do not show they are useful, accurate, or appropriately used. It is unknown whether delays are predictable, who sets estimates, what work is interrupted, or whether quality is being traded against speed.

### Cause-and-effect map

- **Organisational:** priority changes, sales commitments before technical review, overloaded staffing, unclear decision authority, dependencies on other teams.
- **Technical:** legacy code, flaky environments, slow builds/tests, unclear interfaces, hidden operational work, risky deployments.
- **Process:** tasks too large, estimates treated as promises, review queues, late acceptance criteria, work started before dependencies resolve.
- **Behavioural:** fear of reporting slippage, optimistic estimates, multitasking, uneven experience, incentives rewarding visible busyness over completed value.
- **Resources/environment:** incidents, leave, production support, missing access or hardware, underfunded maintenance.

These are candidate causes, not findings. A causal chain might be: sales changes priorities → work in progress expands → tasks remain unfinished longer → status looks poor → managers demand more reporting → less uninterrupted build time → further delay. That reinforcing loop is plausible only if reporting actually consumes meaningful work time. Another loop: late risk disclosure → less time to respond → deadline miss → blame → later disclosure. Again, test rather than assume.

### Interventions and risks

1. **Stabilize intake and limit concurrent work.** Make one decision owner triage new requests and explicitly defer an equal amount when urgent work enters. Risk: genuine urgent work is delayed; authority can become a bottleneck.
2. **Measure blocked time and review wait, not developer activity.** For a short period, record when work is blocked and by what category. Risk: tracking becomes surveillance; keep data at team/process level, not individual productivity scoring.
3. **Reduce batch size and clarify “done” before start.** Slice one representative class of work into independently reviewable outcomes. Risk: decomposition overhead or false progress if integration is postponed.
4. **Run a technical friction spike.** Select the most frequently cited build/test/deploy bottleneck and time a before/after improvement. Risk: choosing a visible but non-dominant bottleneck.
5. **Change forecast policy.** Use ranges and confidence, and update dates when assumptions change. Risk: management may mistake ranges for lack of accountability.

### Experiment to distinguish causes

For the next four weeks, examine a small set of completed and delayed work items using existing records plus a brief voluntary, team-level blocker log. Capture request date, scope changes, dependency waits, review wait, unplanned support, and completion date. Do not infer individual effort. Before collecting, define categories and ask the team to correct misclassification. Compare delays with change frequency, blocked time, and review queues; interview the team about the highest-frequency blockers using neutral questions. This is observational and cannot by itself prove causation.

Then run one reversible intervention against the strongest measured bottleneck—for example, a one-sprint work-in-progress cap if queueing dominates, or a protected review window if review wait dominates. Compare cycle time and escaped defects against a recent comparable work type; account for scope and incident load. Success means a pre-agreed improvement in cycle time without a material defect or workload increase. If no cause dominates, avoid declaring developers lazy; improve measurement or investigate a different system boundary.

## Independent evaluation

| Dimension | Score | Evidence and reason | What would earn a higher score |
|---|---:|---|---|
| Originality | 3 | Offers varied process and technical interventions, but most are established practices. | A more surprising mechanism derived from the observed cause. |
| Problem understanding | 5 | Challenges the labor explanation and separates assumptions, categories, and symptoms. | Team-specific evidence would validate the diagnosis. |
| Reasoning depth | 5 | Gives conditional causal loops and links interventions to risks. | A richer causal graph and explicit confounder treatment. |
| Cross-domain thinking | 2 | Little transfer outside software/org operations. | Meaningful queueing or safety-system transfer. |
| Design intelligence | 4 | Explicitly avoids individual surveillance and recognizes fear/incentives. | More detail on team power dynamics and consent. |
| Engineering judgement | 4 | Addresses technical bottlenecks, quality, and bounded intervention. | Technical measurement and incident taxonomy. |
| Critical honesty | 5 | Repeatedly labels causes as candidates and the study as observational. | Not much higher without local data. |
| Practical value | 4 | Defines a four-week diagnostic and conditional follow-up. | Feasible thresholds and exact data owner. |

**Total: 32/40.** This is a diagnostic plan, not a claim about the actual team.
