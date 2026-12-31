# Changelog

Notable project changes are recorded here. Historical benchmark specifications and results are preserved; improvements to the skill do not retroactively change their criteria or scores.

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
