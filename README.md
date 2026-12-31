# IDEA FORGE

**Version 1.2.0** · Adaptive creative thinking, research, design, engineering, and problem-solving guidance.

IDEA FORGE is a prompt-and-reference skill for exploring useful possibilities, understanding problems, and testing ideas without treating novelty as proof of value. It is not a standalone application or a permanently trained model. Its instructions and reference modules guide the reasoning used in a session.

## What it helps with

- Reframing problems and identifying assumptions.
- Generating approaches with meaningfully different mechanisms.
- Carefully transferring mechanisms between domains.
- Considering people, accessibility, adoption, and system effects.
- Designing practical experiments with honest evidence limits.
- Evaluating feasibility, risks, and alternatives.

## Use

Provide the problem, intended outcome, constraints, and relevant context. IDEA FORGE adapts its depth and selects relevant methods rather than applying every reference to every task. For substantial work, expect it to distinguish facts, assumptions, hypotheses, and unknowns; explain mechanisms and trade-offs; and identify a useful next step.

For current product, scientific, legal, market, or other external claims, research should be performed when suitable tools are available. If it was not performed, the response should say so and avoid unsupported novelty or validation claims.

## Project map

- [`SKILL.md`](SKILL.md) — main orchestration and behavior.
- [`references/`](references/) — focused reasoning resources.
- [`tests/README.md`](tests/README.md) — index and purpose of the independent benchmark suites.
- [`tests/benchmarks/`](tests/benchmarks/) — preserved benchmark specifications.
- [`benchmark-results/`](benchmark-results/) — recorded benchmark responses and evaluations.
- [`CHANGELOG.md`](CHANGELOG.md) — version history.

## Evaluation baseline

The v1.1 creative intelligence benchmark result is **251/320 (Advanced creative problem-solving)**. See [`benchmark-results/final-evaluation.md`](benchmark-results/final-evaluation.md) and the individual challenge responses. This is a historical evaluation of those responses, not a scientific measure of intelligence or evidence that proposed ideas work.

The benchmark suites have different prompts and scoring systems. Use the index in `tests/README.md` to choose the intended suite and apply its rubric unchanged.

## Versioning

For each version: inspect the worktree, improve, verify references and criteria, document changes, commit, push, and confirm the remote. Do not overwrite unrelated work, rewrite shared history, or claim a push without checking it.

See [`CHANGELOG.md`](CHANGELOG.md) for changes.
