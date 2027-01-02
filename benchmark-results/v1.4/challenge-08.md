# Challenge 8 — The Anti-Obviousness Test

## Original prompt

A company wants to improve employee productivity. Its initial proposal is to build an AI assistant that creates task lists, summarises meetings, sends reminders, tracks deadlines, and generates reports. Challenge the entire premise. Investigate: what productivity actually means here, hidden assumptions, whether the proposed solution could make productivity worse, existing solutions that already provide these capabilities, what underlying problem might actually exist, whether removing work beats automating it, whether changing incentives or workflows could solve the problem, and at least five genuinely different directions. Do not automatically recommend building another AI assistant.

## Response

### 1. Challenge the Premise: What Does "Productivity" Actually Mean?

"Employee productivity" is completely undefined in the prompt. Five incompatible definitions produce completely different interventions:
- **Output volume** (tasks closed, reports filed) — easy to game, weak link to business value.
- **Customer/business outcome** (resolved problems, revenue retained, reliable releases).
- **Flow / lead time** (how fast a decision or request moves end-to-end without waiting).
- **Quality & low rework** (getting it right once vs. fixing rushed output).
- **Sustainable capacity** (output without burnout, attrition, or hidden overtime).

### 2. Hidden Assumptions & How the AI Assistant Could Make Things *Worse*

**Hidden assumptions:** (a) employees lack administrative tooling rather than clarity, authority, or focus; (b) meeting/report content is clean, non-sensitive, and worth preserving; (c) generated summaries/tasks are accurate enough to save net time; (d) leadership will interpret tracked deadlines fairly.

**How building it could *lower* real productivity (second-order harms):**
- **The Review Tax:** Employees spend time fact-checking hallucinated summaries, pruning auto-generated task clutter, and correcting misattributed action items — shifting effort from real work to *AI babysitting*.
- **Metabolic Work Inflation:** Making reports and task lists effortless to *generate* increases the *volume* of reports and tasks everyone else must read and respond to (zero-cost broadcast commons).
- **Performative Metric Gaming:** Automated deadline tracking encourages slicing work into trivial checkboxes and ignoring messy high-value problems (Goodhart's Law).
- **Privacy, Trust & Security Erosion:** Recording meetings and indexing internal discussions raises confidentiality, legal retention, and surveillance fears — causing honest risk discussion to move off-record into shadow chats.
- **Build/Maintenance Burden:** Building an internal AI assistant duplicates mature vendor products and traps engineering capacity maintaining prompts, permissions, and connectors indefinitely.

### 3. Existing Solutions Already Cover These Features (Scoped Check)

Based on official documentation summaries inspected in this session (note: **vendor feature docs establish documented capabilities, NOT independent proof of productivity gains for this company**):
- **Microsoft 365 Copilot** documents meeting preparation/recap in Outlook & Teams and an official **Microsoft 365 Copilot Connector for Asana** that indexes Asana workspace tasks for grounded search/context.
- **Asana** documents **Smart Summaries**, **AI Meeting Notes**, and Work Graph-linked action-item context.

Before writing a single line of custom AI code, the company should audit what licenses and native features it *already pays for* — and check whether employees even use them.

### 4. Likely Underlying Problems (Hypotheses, Not Diagnoses)

The desire for summaries, reminders, and reports is often a **symptom** of:
- Too many meetings lacking a real decision or owner.
- Slow/unclear decision rights (work waits in approval limbo, spawning status checks).
- Conflicting priorities and unpriced intake ("everything is P1").
- Duplicated manual reporting across disconnected stakeholders.
- Hidden quality/tooling debt creating constant firefighting.
- Incentives that reward visible busyness and responsiveness over deep completion.

### 5. Six Genuinely Different Directions (Non-AI First)

| # | Direction | Primary Mechanism | Cross-Domain Lens | Risk / Failure Mode |
|---|---|---|---|---|
| 1 | **Sunset & Zero-Base One Report/Meeting Class (Elimination)** | Delete recurring output unless a named decision owner proves it changed a decision in the last quarter | *Ecology / pruning* (remove deadwood redirecting nutrients to live growth) | Deleting a legally/compliance-required audit report (must screen with legal/compliance first) |
| 2 | **Internal "Attention Tax" / Cost-of-Meeting Pricing (Incentive Inversion)** | Require meeting/report requesters to attach a *clear decision + attendee-hour cost tag + pre-read*; cap recurring calendar load per team via budget | *Economics* (internalize an externality so cheap broadcasts stop flooding a shared commons) | Bureaucratic theater if cost tags are mocked; power imbalance lets execs bypass caps |
| 3 | **One-Way Decision Delegation ("Disagree-and-Commit" Thresholds)** | Push low-risk, reversible approvals down to the executing team with clear boundary limits — eliminating upward status reports & wait queues | *Organizational design* (mission command: state intent + guardrails, not micromanaged steps) | Over-delegating irreversible/regulated decisions causes costly errors |
| 4 | **Asymmetric "Quiet Blocks" + Batch Sync Windows (Temporal Redesign)** | Carve protected multi-hour uninterrupted focus blocks; bundle non-urgent questions into narrow daily async/batch windows | *Computer science* (interrupt coalescing / batching stops CPU thrashing from context switches) | Hurts urgent customer-facing roles unless an explicit on-call rotation handles real emergencies |
| 5 | **Visible Intake Trade-Off Board ("No Silent Addition")** | Force leadership to name *which active item pauses* whenever a new urgent project enters — replacing invisible overload with explicit choices | *Manufacturing* (pull-based kanban capacity limit prevents WIP explosion) | Political friction; leaders may resist visible trade-offs and push off-board favors |
| 6 | **Narrow Draft-Only Copilot Pilot (Only *If* Clerical Bottleneck Verified)** | Enable an *existing licensed* vendor tool strictly opt-in for draft-only recaps with source links, short retention, human edit, and **zero** employee scoring | *Engineering least-privilege* (narrow bounded helper vs. custom autonomous platform) | Residual confidentiality, accuracy-review tax, and silent surveillance perceptions |

### 6. Recommended First Step: Measure Before Building

Do **not** approve building an internal AI assistant yet. Run a **2-week, worker-co-designed Work-Friction Inventory** across one willing department (zero surveillance, zero message content capture, zero individual ranking):
1. List every recurring meeting and status report, its estimated team-hours/week, its **named decision owner**, and *the last concrete decision it actually changed* (check compliance/legal retention before touching anything).
2. Classify top delays across 3 buckets: *waiting for approval*, *too many concurrent priorities*, vs. *clerical note-taking/formatting*.
3. **Decision rule (`stakeholder-set` after reviewing inventory):**
   - If >1 recurring meeting/report drives zero decisions → pilot **Direction 1 (removal)** first (reversible: restore if decision quality slips).
   - If approval wait or priority churn dominates → pilot **Direction 3 or 5** (zero AI needed).
   - **Only** if clerical summarization genuinely consumes large verified hours *after* removing unnecessary meetings/reports → test **Direction 6** (existing vendor tool, NOT a custom build) with opt-in consent and explicit measurement of *review/correction time* alongside saved time.

**Epistemic status:** Strategic proposal / unexecuted inventory. Vendor documentation summaries confirm feature existence only; no company data or measured productivity gains exist.

## Evaluation

| Dimension | Score | Response Evidence |
|---|---:|---|
| Originality | 4 | Moves cleanly beyond generic "delete a report" into internalizing meeting externalities (attention tax / cost-of-meeting pricing), mission-command decision delegation, and interrupt-coalescing quiet blocks. |
| Problem understanding | 5 | Unpacks five competing definitions of productivity and exposes second-order AI harms (review tax, metabolic work inflation, Goodharting, trust erosion). |
| Reasoning depth | 5 | Connects hidden assumptions directly to failure loops, existing licensed vendor alternatives, and sharply distinct causal mechanisms. |
| Cross-domain thinking | 4 | Grounded transfers from economics (externality pricing), computer science (interrupt coalescing), manufacturing (kanban pull), and mission command (org design); ecology pruning is lighter. |
| Design intelligence | 5 | Co-designed non-surveillance inventory, confidentiality/shadow-chat warning, power-imbalance risk, and on-call accommodation for urgent roles. |
| Engineering judgement | 4 | Avoids redundant custom AI build, checks existing licensed tools, and measures net time *including correction/review tax*. |
| Critical honesty | 5 | Explicitly qualifies Microsoft/Asana official doc summaries as feature existence — *not* independent effectiveness evidence — and claims zero company data. |
| Practical value | 4 | Immediately runnable 2-week inventory with explicit branch decision rules; concrete company baseline/thresholds remain to be collected. |
| **Total** | **36/40** | |
