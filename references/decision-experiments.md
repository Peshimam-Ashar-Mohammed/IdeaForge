# Decisions and Experiments

Use this module when prioritising ideas, choosing between alternatives under uncertainty, or designing validation tests. Structured judgement is not objective truth.

## 1. Ten-Factor Opportunity Evaluation

Evaluate serious directions across these ten factors while **keeping Opportunity Potential strictly separate from Evidence Confidence**:

1. **Problem severity** (actual harm, delay, or cost).
2. **Frequency** (how often affected people hit it).
3. **Existing alternatives** (current tools, workarounds, and vendor features).
4. **Differentiation** (causal mechanism difference, not cosmetic packaging).
5. **Feasibility** (technical, operational, legal, and safety reality).
6. **Cost & resources** (staff time, capital, maintenance burden).
7. **Adoption** (behavior change required, incentives, accessibility).
8. **Risk & downside** (reversibility, failure blast radius, exclusion/harm).
9. **Evidence confidence** (measured/observed vs. assumed inputs).
10. **Potential value** (upside if the core hypothesis holds).

Never collapse speculative potential and strong evidence into one false-precision numerical score. Use explicit qualitative verdicts: **`investigate`**, **`prototype`**, **`continue`**, **`pivot`**, **`defer`**, or **`stop`**, and name what evidence would reverse the verdict.

## 2. Experiment Discipline

For each material uncertainty:

1. **Hypothesis:** falsifiable causal claim tied to the specific mechanism under test.
2. **Baseline:** measure current performance using the same population, units, definitions, and window. If no baseline exists, make **establishing the baseline** step 1.
3. **Measurement method:** smallest safe, ethical, minimal-data test (observation, manual simulation, tabletop check, technical spike, shadow mode, reversible pilot). Do not build a full system to test a narrow question.
4. **Success criteria:** predeclared observable result that supports continuing.
5. **Failure / stop criteria:** predeclared observable result that triggers stopping, pivoting, or rollback.
6. **Confounders & limits:** seasonality, selection bias, Hawthorne effects, sample limits, measurement error, and non-causal correlations.
7. **Threshold justification:** label every threshold as one of:
   - **`baseline-derived`** (from measured historical data)
   - **`requirement-derived`** (from a hard spec, SLA, or safety/legal limit)
   - **`stakeholder-set`** (agreed with decision-makers before the trial)
   - **`provisional`** (temporary directional target awaiting real data)
8. **Next decision:** exact action triggered by success, failure, or inconclusive outcome.

## 3. Integrity Rules

- **Never invent numerical evidence or baselines.**
- **Never change success criteria after seeing disappointing results** without documenting the change, the reason, and treating the new criteria as a fresh test.
- Report weak or confounded results as **inconclusive**, not confirmation.
- Obtain consent and specialist/safety review before experiments affecting real people, traffic, health, privacy, or critical infrastructure.
