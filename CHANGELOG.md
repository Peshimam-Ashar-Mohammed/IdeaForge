# Changelog

Notable project changes are recorded here. Historical benchmark specifications and results are preserved; improvements to the skill do not retroactively change their criteria or scores.

## 1.4.0

- Replaced the flat, overlapping ~600-line `SKILL.md` and 23 modules with a concise adaptive orchestrator, a 12-engine I/O interaction contract, 7-way artifact separation, and 9 focused active reference modules. Preserved all 23 v1.3 specialist modules unchanged under `references/archive/v1.3/`.
- Strengthened mechanism discovery with concrete causal-shift prompts across all 12 moves, an anti-rut check, a 10-step exploration procedure, cosmetic-variant filtering, and zero-forced-novelty rules.
- Strengthened cross-domain transfer with an 11-step protocol and an 18-discipline structural-tension index, plus explicit boundary-gap, counterexample, safety-review, and disconfirming-test requirements.
- Completed human design, engineering threat-modeling/claim-ladder, 10-step research + 6 epistemic labels, 10-factor decision/experiment threshold integrity, and 6-step learning/practice modules.
- Upgraded `ideaforge_knowledge/` with stable deterministic passage IDs, v1.3 FTS migration, exact-phrase and author/title/subject filtering, safe FTS5 punctuation fallback (preserving boolean operators), `book_id` path-traversal validation, metadata edit validation, full-library `reindex()` pre-checks, orphaned-row checks in `check()`, EPUB spine ordering, optional PDF page markers, and lexical near-duplicate flagging in `mechanism_diversity()`.
- Added `tests/test_skill_integrity.py` and expanded `tests/test_knowledge_library.py` (31 tests total: 30 passed, 1 skipped because optional `pypdf` is not installed).
- Completed independent v1.4 Creative Intelligence Benchmark (`279/320`, +8 vs v1.3's `271/320`), architecture audit, implementation plan, and release report under `benchmark-results/v1.4/`. Original benchmark rubric and v1.1–v1.3 results remain unchanged.

## 1.3.0

- Added a local SQLite FTS5 book library for TXT, HTML, EPUB and optional PDF extraction, with source separation, checksums, duplicate detection, attribution, health checks and explicit confirmation for removal.
- Added a curated Project Gutenberg catalog, evidence-grounded reasoning guidance, mechanism-diversity helper and local library workflow.
- Added the isolated v1.3 benchmark and tests while preserving v1.1 and v1.2 result files.

## 1.2.0

- Added a root README and a tests index documenting the three distinct benchmark suites and their separate rubrics.
- Moved the existing benchmark specifications into `tests/benchmarks/` without changing their contents.
- Added a mechanism-diversity check to help distinguish causal approaches from cosmetic variations.
- Strengthened domain transfer to require mechanism, operating conditions, target adaptation, analogy limits, and a way to reject a transfer.
- Added baseline and threshold-source discipline to experiment design.
- Clarified that the internal 1–10 idea scorecard is not a benchmark rubric.
- Preserved the v1.1 benchmark responses and 251/320 result unchanged.

## 1.1.0

- Recorded the eight-challenge creative intelligence benchmark and its independent evaluations.
- Baseline result: 251/320, Advanced creative problem-solving.
