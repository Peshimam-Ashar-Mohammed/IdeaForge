# Challenge 5 — Root-Cause Problem Solving

## Original prompt

A small software development team regularly misses deadlines. Management believes developers are not working hard enough. The team already uses task management software, daily meetings, project deadlines, code reviews, and progress reports. Despite this, delays continue. Do not accept management's explanation as fact. Identify assumptions, construct a cause-and-effect analysis, explore organisational, technical, behavioural, and process causes, identify feedback loops, distinguish symptoms from root causes, propose at least four interventions with risks, and design an experiment to identify which explanation is most likely. Do not automatically recommend more meetings, stricter deadlines, or additional tracking software.

## Response

### 1. Facts vs. Hidden Assumptions

**Only stated fact:** deadlines are repeatedly missed despite task software, daily meetings, deadlines, code reviews, and progress reports.

**Management's explanation ("not working hard enough") is an unproven attribution, not evidence.** Hidden assumptions inside the prompt:
1. Deadlines are realistic relative to actual scope, uncertainty, and team capacity.
2. Time spent in code reviews, daily meetings, progress reports, and task tools is free or negligible.
3. The team controls all dependencies required to finish work.
4. Effort is the binding constraint (as opposed to waiting, rework, context switching, or bad architecture).
5. "Working harder" reduces cycle time rather than increasing defects and rework.

**Historical lens (local library, not modern proof):** In *The Principles of Scientific Management* (Chapter I, `pg-6435:02b393b042809ce8dcfc2c30`, Project Gutenberg US PD notice), F. W. Taylor famously framed low output as worker "soldiering" fixable by intimate management cooperation and standardized systems. That 1911 industrial lens is historically illuminating — it illustrates how *management assumptions about effort* have long been intertwined with *systemic process design* — **but it does not describe modern software teams and must never be treated as evidence here.**

### 2. Symptoms vs. Competing Root-Cause Hypotheses

**Symptom:** missed deadlines (and potentially rising reporting friction). Notice that *all five existing tools* (task boards, daily standups, deadlines, reviews, progress reports) can coexist with — or even amplify — hidden delays.

| Category | Competing Root-Cause Hypotheses | Observable Signature (If True) |
|---|---|---|
| **Organisational** | Late stakeholder decisions, shifting scope mid-sprint, competing exec priorities, missing authority to say "no" | High rate of mid-flight scope additions, tickets stalled in "Waiting for product/approval" |
| **Technical** | Slow/flaky CI, fragile legacy code, missing automated tests, painful local setup, unplanned prod incidents | Long PR cycle, frequent post-merge hotfixes, high ratio of unplanned interrupt work |
| **Process** | Oversized tasks hiding unknowns, review queues (everyone codes, few review), inconsistent "done" definition, excessive WIP | Many items "In Progress" simultaneously; items spend more days *waiting* than *actively edited* |
| **Behavioural** | Fear of delivering bad news (sandbagging or hiding risk until day 14), sunk-cost polishing, hero/bottleneck concentration on 1 senior dev | Status stays "green" until just before due date; knowledge concentrated in single reviewer |

### 3. Cause-and-Effect Chains & Feedback Loops

**Cross-domain lens — Queuing Theory (Little's Law, mathematics/operations) & Control Theory (delayed feedback):**
- *Little's Law:* `Average Cycle Time = Work in Progress / Throughput`. Adding pressure to *start* more tickets (higher WIP) mathematically lengthens delivery time **even if effort stays constant or increases**.
- *Where the analogy breaks:* Software tasks are *non-uniform* and discover hidden complexity mid-flight; throughput is not a fixed pipe capacity. Still, the direction (excess WIP + wait queues drive delay) is a classic testable structural hypothesis.

**Two plausible reinforcing feedback loops (hypotheses, not yet diagnosed):**
1. **The Pressure–Silence–Rework Loop (R1):**
   `Optimistic deadline → rushed/cut corners → defects & flaky code → unplanned rework & debugging → missed deadline → management adds pressure & reporting overhead → developers hesitate to surface risks early → next deadline set optimistically again.`
2. **The Overhead–Fragmentation Loop (R2):**
   `Delays occur → extra progress reports & tighter checkpoints consume maker time → shorter uninterrupted coding blocks → slower reviews & higher context switching → longer cycle time → more delays.`

### 4. Five Interventions (Different Mechanisms, Zero Extra Meetings/Tracking/Deadlines)

| # | Intervention | Causal Mechanism | Risk / Unintended Effect |
|---|---|---|---|
| 1 | **Explicit Intake Stop-List ("One In, One Out" WIP Cap)** | Queuing/WIP constraint (replaces willpower with structural capacity limit) | Stakeholders route urgent requests through back-channels (shadow work); urgent production bugs stall if no explicit reserve exists |
| 2 | **Time-Boxed Unplanned/Support Reserve** | Resource separation (decouples reactive incidents from planned project flow) | If reserve is badly sized, team either under-commits visibly or constantly drains it; requires honest incident logging |
| 3 | **Single-Page Decision & "Done" Contract Before Start** | Elimination + upstream boundary shift (catches hidden scope & approval waits *before* clock starts) | Feels bureaucratic if applied to tiny fixes; late stakeholders may bypass it and blame the team |
| 4 | **Protect Wait-State Reduction (First-Review SLA via Pull Priority)** | Flow optimization — **finishing before starting** (shrinks idle review queues instead of adding coding hours) | Junior devs may feel blocked from starting new features; shallow rubber-stamp reviews if "fast" replaces "thorough" |
| 5 | **Blameless Early-Risk Escalation Covenant (Subtracted Status Reports)** | Incentive redesign + psychological safety (trades defensive reporting theater for honest early warning) | **Fails instantly** if management punishes the first developer who surfaces a red flag; risk of crying wolf if criteria aren't concrete |

### 5. Diagnostic Experiment (Identify the Dominant Cause *Before* Fixing)

**Why diagnose first:** Applying a WIP cap to a flaky-CI problem wastes trust; fixing CI won't stop mid-sprint scope churn.

**Four-week, team-level, non-punitive diagnostic (zero new tracking tool; zero individual rankings):**
1. **Baseline reconstruction (Weeks 1–2, existing Git/ticket timestamps only):**
   For the last 20–30 completed tickets (or current stream), split total lead time into **Active Work Time** vs. **Wait Time** (waiting on review, stakeholder decision, environment/CI, blocked dependency, or unplanned interrupt). Also tally: *scope changes after start*, *reopened/hotfix rate*, and *WIP per team*.
2. **Team-validated lightweight tagging (Weeks 3–4):**
   Ask the team to drop **one** plain blocker tag on existing tickets when stalled (e.g., `decision-wait`, `review-queue`, `ci/tech`, `scope-add`, `interrupt`, `unknown`). **Explicit rule:** aggregate *only at team level*; never display per-developer counts.
3. **Predeclared decision tree (thresholds are `provisional` — agree concrete cutoffs with the team after viewing baseline distribution):**
   - If **wait time ≫ active coding time** → prioritize *Intervention 4* (review/decision queue) or *Intervention 1* (WIP cap).
   - If **scope-adds / unlogged interrupts** dominate → prioritize *Intervention 2* (interrupt reserve) or *Intervention 3* (intake trade-off).
   - If **CI failure / hotfix rework** dominates → invest in build/test stability rather than deadlines.
   - If **everything shows green until deadline day** → prioritize *Intervention 5* (safe early risk escalation).
4. **Confounders & stop rule:** Holidays, major releases, or departing staff distort 4-week windows; mark inconclusive if skewed. **Stop immediately** if management uses blocker tags to evaluate individuals — that corrupts the data source and triggers Loop R1.

**Epistemic status:** Unvalidated diagnostic proposal. No company records, codebases, or team interviews were inspected.

## Evaluation

| Dimension | Score | Response Evidence |
|---|---:|---|
| Originality | 3 | Interventions (WIP cap, interrupt reserve, finish-before-start, safety covenant) are grounded operational practices rather than novel inventions, though framed cleanly with zero extra meetings/tracking. |
| Problem understanding | 5 | Rejects management's effort attribution, surfaces five hidden assumptions, and separates missed-date symptoms from competing causes. |
| Reasoning depth | 5 | Explicit R1/R2 reinforcing feedback loops, four cause categories, and diagnostic-matched decision tree. |
| Cross-domain thinking | 4 | Transfers queuing theory (Little's Law) with explicit non-uniformity break, plus attributed Taylor 1911 historical lens without treating it as modern fact. |
| Design intelligence | 4 | Protects psychological safety via team-level aggregation and flags punishment risk corrupting data; zero team interviews performed. |
| Engineering judgement | 4 | Separates flaky CI/rework/prod interrupts from process delays and guards against rubber-stamp reviews. |
| Critical honesty | 5 | Distinguishes Taylor historical passage from current evidence, labels loops as hypotheses, and warns about confounders and inconclusive windows. |
| Practical value | 4 | Uses existing Git/ticket data for a zero-new-tool 4-week diagnostic tied to distinct interventions; numeric thresholds await baseline. |
| **Total** | **34/40** | |
