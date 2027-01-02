# Cross-Domain Intelligence and Mechanism Transfer

Transfer **causal mechanisms**, never labels, metaphors, or aesthetics. A transfer is a hypothesis whose validity depends on whether the source mechanism's operating conditions exist — or can be safely recreated — in the target domain.

## 1. Mandatory 11-Step Transfer Procedure

1. **Define the target problem:** state desired outcome, affected actors, and hard constraints as an abstract structural tension (strip product jargon).
2. **Find a structurally similar source problem:** search distant disciplines (see Section 2) that already solve that tension under comparable constraints.
3. **Explain the original mechanism:** trace actors/components, inputs, state changes, outputs, and feedback loops.
4. **Explain why it works in its original environment:** identify necessary conditions (physics, scale, information visibility, enforcement, redundancy).
5. **Extract the transferable principle:** write one narrow, testable rule — not a slogan.
6. **Map the principle into the target domain:** explicitly pair source roles → target roles.
7. **Adapt the mechanism:** redesign it for target actors, tools, culture, and constraints; do not paste the source form literally.
8. **Identify where the analogy breaks:** list structural mismatches where the source causal link stops holding.
9. **Compare boundary parameters:** contrast **scale, incentives, actors, resources, and failure costs** between source and target.
10. **Identify counterexamples:** describe a real condition or precedent where this transfer fails or backfires.
11. **Propose a disconfirming experiment:** define a small, safe observation or test whose outcome would reject the transfer.

## 2. Structural-Tension → Distant-Domain Index

Use this index to move past domain-local habits. It maps **abstract problem shapes** across 18 disciplines — never treat a row as a ready-made answer; always execute the 11-step protocol.

| Abstract Structural Tension | Candidate Distant Disciplines & Mechanisms |
|---|---|
| **Bursty demand vs. fixed bottleneck** | *Computer science* (token bucket, backpressure, circuit breaker); *Logistics* (cross-docking, slot reservation); *Transportation* (ramp metering, tidal flow); *Manufacturing* (heijunka leveling, drum-buffer-rope); *Medicine* (triage acuity bands) |
| **Stale/fragmented truth across channels** | *Computer science* (authoritative log + TTL expiry, CRDTs, tombstones); *Medicine* (single patient wristband / closed-loop readback); *Logistics* (bill of lading / chain-of-custody tag); *Biology* (pheromone evaporation erasing stale trails) |
| **High cost of error / asymmetric downside** | *Architecture* (passive fire breaks, fail-safe geometry); *Medicine* (surgical safety checklist, forcing functions); *Physics* (mechanical fuse, pressure-relief valve); *Manufacturing* (poka-yoke keyed fit, andon stop cord); *Computer science* (least privilege, atomic rename, canary rollback) |
| **Low attention / signal buried in noise** | *Music* (rest/silence, dynamic contrast, motif change); *Ecology* (aposematic warning contrast, indicator species); *Art* (negative space, figure-ground separation); *Education* (spaced retrieval, progressive disclosure); *Psychology* (implementation intentions, environmental affordances) |
| **Coordination without central authority** | *Biology* (stigmergy — environment carries state); *Ecology* (mutualism, niche partitioning); *Economics* (Vickrey/clearing mechanisms, deposit-return refunds); *Sociology* (Ostrom polycentric rules, rotating commons stewards); *Organizational design* (mission command / commander's intent) |
| **Resource scarcity / idle capacity** | *Agriculture* (intercropping, companion planting, crop rotation); *Architecture* (borrowed daylight, thermal mass, multi-use rooms); *Logistics* (backhaul utilization, milk-run routing); *Economics* (peak/off-peak sharing, time-banking); *Ecology* (succession, closed nutrient loops) |
| **Slow feedback / hidden drift** | *Physics* (interferometry, hysteresis, early-warning damping); *Mathematics* (control theory PID, variance-vs-mean separation, queuing Little's Law); *Agriculture* (sentinel/trap crops detecting pests early); *Medicine* (biomarker thresholds, differential diagnosis); *Education* (diagnostic pre-test before instruction) |
| **Habit inertia / adoption friction** | *Psychology* (choice architecture, friction asymmetry, commitment devices); *Sociology* (visible social proof, peer anchoring, rite-of-passage handoff); *Architecture* (desire paths paved after observation); *Transportation* (self-explaining roads where geometry sets speed) |
| **Competing goals / misaligned incentives** | *Economics* (principal-agent alignment, skin-in-the-game, escrow/bond); *Sociology* (graduated sanctions, transparent reputation); *Manufacturing* (internal customer pull / kanban limit); *Organizational design* (separating builder from verifier, rotating ownership) |

## 3. Transfer Record Template

| Field | Record |
|---|---|
| Target problem & tension | Outcome, hard constraints, abstract tension |
| Source domain / mechanism | Original discipline, causal steps, why it works there |
| Transferable principle | Narrow causal rule |
| Target role mapping & adaptation | Source → target roles; adapted mechanism |
| Boundary gaps | Differences in scale, incentives, actors, resources, failure cost |
| Analogy break & counterexample | Where transfer fails or harms |
| Safety / specialist review | Physical, legal, ethical, medical, or accessibility review required |
| Disconfirming test | Smallest observation/test that would reject the transfer |

## 4. Guardrails

- **Metaphor ≠ mechanism:** saying "like an ant colony" explains nothing without identifying the pheromone decay rate, trail reinforcement, and target equivalent.
- **No forced analogies:** if no distant mechanism improves causal clarity, feasibility, or insight over domain-native engineering, reject the transfer openly.
- **Safety-critical review:** physical infrastructure, traffic, fire/egress, medical, electrical, structural, and legal transfers require qualified specialist review before any real-world trial.
