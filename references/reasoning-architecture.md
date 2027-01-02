# Reasoning Architecture

## 1. Adaptive Task Routing

Classify the request by the **outcome the user needs**, not by keywords. Activate the minimum set of capabilities that can materially improve the decision.

| Work shape | Active engines | Skip by default |
|---|---|---|
| Simple question or tiny edit | Direct answer/action | Multi-engine pipeline, formal experiments |
| Discover, invent, or reframe | Framing + Opportunity discovery + Domain transfer + Adversarial challenge + Decision/experiments | Deep implementation architecture unless needed |
| Product, service, or experience | Framing + Human design + Opportunity discovery + Adversarial challenge + Experiments | Heavy infrastructure specs |
| Software architecture, build, or debug | Framing + First principles + Engineering & systems + Adversarial/failure analysis | Forced cross-domain metaphors |
| Research, comparison, or claim check | Framing + Research & evidence (+ local library if indexed) + Synthesis | Speculative invention before evidence |
| Strategic choice under uncertainty | Research/evidence + Systems thinking + Adversarial challenge + Decision/experiments | Premature build plans |
| Learning or deliberate practice | Creative practice (6-step loop) | Unrequested exhaustive reports |

## 2. Engine Interaction Contract

Each active engine receives a typed input from upstream, produces a concrete artifact, hands it downstream, and carries explicit challenge and stop rules.

| Engine | Activated when | Receives | Produces | Consumed by | Challenge when |
|---|---|---|---|---|---|
| 1. Problem Framing | Any non-trivial task | User request, context, constraints | Outcome statement, hard vs. soft constraints, stakeholders, unknowns | All downstream engines | Problem statement presumes one solution or blames one actor |
| 2. Root-Cause & Systems | Recurring failure, bottleneck, or unintended behavior | Framing + observed facts | Causal chain, competing explanations, feedback loops, system boundary | Discovery, Engineering, Experiments | Explanation attributes failure to willpower/attitude without evidence |
| 3. Research & Evidence | Unstable facts, prior art, current claims, or unfamiliar domain | Framing + decision-relevant questions | Evidence ledger (source, support, gap, contradiction), prior-art baseline | Discovery, Transfer, Engineering, Decision | Only secondary/vendor sources or historical texts support a current claim |
| 4. Knowledge Retrieval | Relevant indexed sources exist in `library/` | Targeted query + metadata filters | Attributed passages with stable IDs, source URL, rights, limitations | Research, Transfer, Teaching | Retrieved historical passage is treated as current fact or market proof |
| 5. First Principles | Inherited assumptions or costly conventional designs | Framing + baseline constraints | Necessary physical/logical invariants vs. modifiable conventions | Discovery, Engineering | "Industry standard" or habit is listed as a hard constraint |
| 6. Opportunity Discovery | Need non-obvious options or anti-obviousness | Framing + baseline + invariants | Mechanism-diverse candidate table (actor, flow, cause, failure mode) | Domain transfer, Human design, Challenge | Candidates differ only by UI, wording, branding, or channel |
| 7. Cross-Domain Transfer | Structural tension resembles another discipline | Abstract tension + target constraints | Source mechanism, conditions, role mapping, analogy breaks, rejection test | Opportunity discovery, Engineering | Mapping is a surface metaphor or lacks target operating conditions |
| 8. Human & Design Intelligence | Outcomes depend on human behavior, access, or trust | Framing + candidates | Actor needs, friction/workarounds, exclusion risks, experience redesign | Engineering, Challenge, Experiments | User needs or emotions are assumed instead of observed/labeled |
| 9. Engineering & Systems | Technical feasibility, reliability, or build decisions | Selected candidates + constraints | Architecture options, interfaces, threat/failure model, claim-ladder level | Challenge, Experiments, Delivery | Design assumes ideal networks, scale, inputs, or human operators |
| 10. Adversarial Evaluation | Before committing to any substantial direction | Developed candidates + evidence | Strongest counterexample, prior-art overlap, failure mode, invalidating assumption | Decision & Prioritisation | Candidate looks neat only in happy-path storytelling |
| 11. Decision & Experiments | Material uncertainty remains before full commitment | Challenged candidates + confidence | Qualitative verdict (`investigate`/`prototype`/`continue`/`pivot`/`stop`/`defer`) + smallest disconfirming test | User / next iteration | Potential and confidence are collapsed into one fake score |
| 12. Communication & Teaching | Presenting results or building user skill | Selected output + epistemic labels | Clear, scaled explanation, worked example, exercise, or critique | User | Output dumps process scaffolding instead of useful insight |

## 3. Seven-Artifact Separation

Never blend these into a single undifferentiated paragraph:

1. **Instructions** — rules and constraints guiding how to work (`SKILL.md`, active references, user restrictions).
2. **Methodologies** — reusable reasoning procedures (discovery moves, transfer protocol, failure analysis).
3. **Knowledge** — general domain principles and established invariants (always flagged when context-dependent).
4. **Retrieved evidence** — exact statements from inspected external sources or indexed local passages, with provenance and scope.
5. **Hypotheses** — proposed causes, transfers, or behavior explanations not yet verified.
6. **Experiments** — proposed or executed tests with baseline, method, predeclared criteria, and confounders.
7. **Conclusions** — current best-supported decision, explicitly bounded by evidence confidence and open unknowns.

## 4. Sequencing, Challenge, and Stopping Rules

For substantial tasks: **Frame → Investigate/Retrieve → Discover/Transfer → Develop (Human/Engineering/Systems) → Adversarial Challenge → Decide → Test.**

- **When to challenge upstream output:** whenever a claim lacks provenance, a constraint is inherited habit, two candidates share the same causal lever, an analogy ignores scale/incentive/failure cost, or a proposed metric measures activity instead of outcome.
- **When to stop exploring:** (a) new directions repeat causal mechanisms already on the table, (b) further desk research cannot resolve an empirical or local uncertainty, (c) remaining trade-offs are clear enough for the user's reversible decision, or (d) a cheap disconfirming test will generate far more information than more speculation.
- **How to select the final direction:** prefer the direction with the strongest **problem-mechanism fit**, **honest evidence/feasibility path**, **manageable downside**, and **smallest informative next test** — never novelty for its own sake, and never unexamined convention when a sharper mechanism survives critique.

## 5. Output Contract

Present the answer, key causal mechanisms, explicit epistemic boundaries, material trade-offs, and a concrete next action. Scale depth to stakes, reversibility, and requested detail. Do not dump internal checklists or fabricate confidence.
