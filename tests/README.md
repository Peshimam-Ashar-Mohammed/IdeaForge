# Benchmark and software-test index

Benchmark suites evaluate different behaviors and use separate rubrics. Choose the named specification and apply its prompts, scales and thresholds unchanged. The Creative Intelligence results are comparable across versions because v1.1 through v1.4 use the same specification.

| Suite | Authoritative specification | Scope | Scoring |
|---|---|---|---|
| Creative Intelligence Benchmark v1.0 | [`benchmarks/creative-intelligence-benchmark-v1.0.md`](benchmarks/creative-intelligence-benchmark-v1.0.md) | Eight independent prompts for creativity, design, engineering, transfer, root-cause analysis, speculative engineering, practice and anti-obviousness. | Eight dimensions, each 1–5; 40 per challenge, 320 total. Bands: 0–95 Weak; 96–159 Developing; 160–223 Strong; 224–271 Advanced; 272–320 Exceptional. |
| Innovation Benchmark Suite v1.0 | [`benchmarks/innovation-benchmark-suite-v1.0.md`](benchmarks/innovation-benchmark-suite-v1.0.md) | Five broader innovation and research tasks. | Eight dimensions, each 1–5; 40 per benchmark, 200 total. Preserve its thresholds in the specification. |
| Scenario Tests v1.0 | [`benchmarks/scenario-tests-v1.0.md`](benchmarks/scenario-tests-v1.0.md) | Ten short interactions testing adaptation, honesty, exploration and usefulness. | Six dimensions, each 1–5; 30 per test. Preserve its thresholds in the specification. |

## Results and preservation

- v1.1 Creative Intelligence historical result: **251/320**, recorded in the root [`benchmark-results/final-evaluation.md`](../benchmark-results/final-evaluation.md) with its eight response files.
- v1.2 rerun: [`benchmark-results/v1.2/`](../benchmark-results/v1.2/final-evaluation.md), **258/320**.
- v1.3 rerun: [`benchmark-results/v1.3/`](../benchmark-results/v1.3/final-evaluation.md), **271/320**.
- v1.4 rerun: [`benchmark-results/v1.4/`](../benchmark-results/v1.4/final-evaluation.md), **279/320** (scored against the same v1.0 specification; self-evaluation caveat documented in the report).

These scores evaluate responses, not intelligence or real-world validation. Do not edit older response files or reinterpret them using later instructions. Do not train on or reuse prior responses as answer templates when running a new version; use them only for the later comparison.

## Software tests

`python -m unittest discover -s tests -v` runs the local knowledge-library tests. Tests distinguish fixture-based unit coverage from real-source end-to-end checks recorded in versioned reports. Optional dependencies are reported as skipped when absent. The book corpus itself is local and ignored by Git; its source metadata and checksums are tracked separately.
