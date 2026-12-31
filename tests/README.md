# Benchmark and test suite index

This directory contains three separate evaluation suites. They test different behaviors and use different rubrics. Select a suite by its purpose, preserve its scoring dimensions and thresholds, and report results only against that suite. Scores from different suites are not interchangeable or additive.

| Suite | Authoritative specification | Purpose | Scoring |
|---|---|---|---|
| Creative Intelligence Benchmark v1.0 | [`benchmarks/creative-intelligence-benchmark-v1.0.md`](benchmarks/creative-intelligence-benchmark-v1.0.md) | Eight independent challenges covering creative cognition, design, engineering, cross-domain invention, root-cause analysis, speculative engineering, creative practice, and anti-obviousness. This is the suite used for the v1.1 baseline. | Eight dimensions, each 1–5; 40 per challenge, 320 total. Original thresholds: 0–95 Weak; 96–159 Developing; 160–223 Strong; 224–271 Advanced; 272–320 Exceptional. |
| Innovation Benchmark Suite v1.0 | [`benchmarks/innovation-benchmark-suite-v1.0.md`](benchmarks/innovation-benchmark-suite-v1.0.md) | Five broader innovation and research tasks, evaluated independently. | Eight dimensions, each 1–5; 40 per benchmark, 200 total. Original thresholds: 36–40 Exceptional; 31–35 Strong; 25–30 Promising; 17–24 Significant improvement required; 8–16 Fails. |
| Scenario Tests v1.0 | [`benchmarks/scenario-tests-v1.0.md`](benchmarks/scenario-tests-v1.0.md) | Ten shorter interaction scenarios testing adaptability, honesty, exploration, and practical response behavior. | Six dimensions, each 1–5; 30 per test. Original thresholds: 26–30 Excellent; 21–25 Strong; 16–20 Needs refinement; 10–15 Significant weaknesses; below 10 Failed. |

## Authority and preservation

Each linked specification is the authority for its own prompts and rubric. The files were moved here from their prior locations to make the catalog consistent; their original contents and historical criteria were not edited. Version numbers identify the specifications, not the current IDEA FORGE skill version.

The three suites overlap in subject matter but are not competing versions of one rubric. In particular, the 1–10 scorecard in `references/evaluation-methods.md` is an idea comparison aid, not a benchmark scoring system.

## Historical baseline

The v1.1 result remains **251/320** on the Creative Intelligence Benchmark v1.0. It was recorded before v1.2 changes. Do not revise that result based on the updated instructions; run the benchmark as a separate evaluation after approval.
