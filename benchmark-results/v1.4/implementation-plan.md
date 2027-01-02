# IDEA FORGE v1.4 — Implementation Plan

## Objective

Upgrade IDEA FORGE from `v1.3.0` (`0d1f793c42d9ca0b983c0a0dcc8b7e86ecab722b`) to a genuinely more coherent, original, cross-domain, reliable, and well-tested `v1.4.0` release — preserving all historical benchmark specifications, scores, and private-data boundaries.

## Baseline Findings

- **Historical benchmarks:** v1.1 `251/320`, v1.2 `258/320`, v1.3 `271/320` (Creative Intelligence Benchmark v1.0, Advanced band `224–271`).
- **Automated baseline tests (pre-edits in this pass):** `18` tests in `tests/test_knowledge_library.py` (`17` passed, `1` skipped because optional `pypdf` is not installed). Local library `check` returned `OK` with 5 indexed Project Gutenberg books.
- **Uncommitted draft state inherited:** Active reference consolidation, `ideaforge_knowledge/` v1.4 migration/stable IDs, and an initial v1.4 benchmark draft (`270/320`, −1 vs v1.3) were already present in the working tree. Key weaknesses remained in originality (−2), cross-domain thinking (−3), reference module completeness, library safety/query robustness, automated skill QA, and missing audit/release reports.

## Planned Changes

1. **Preserve history and safety boundaries:** Never edit `tests/benchmarks/`, `benchmark-results/` v1.1–v1.3, `data/books/` provenance, or commit anything under `library/`.
2. **Strengthen orchestration & active references (without bloating `SKILL.md`):**
   - `references/reasoning-architecture.md`: Add explicit engine I/O interaction contract (receives, produces, consumer, activation trigger, challenge rule, stop rule) and 7-way artifact separation.
   - `references/opportunity-discovery.md`: Upgrade all 12 discovery moves with concrete causal-mechanism prompts, add the 10-step exploration procedure, anti-cosmetic mechanism grouping, and zero-forced-novelty rule.
   - `references/domain-transfer.md`: Add the 11-step mandatory transfer protocol and an 18-discipline structural-tension lookup index (domain-agnostic, no benchmark answers).
   - `references/human-design.md`: Cover full behavioral, cognitive, trust, privacy, accessibility, beginner/expert, and exclusion criteria, plus link to design exercises.
   - `references/engineering-systems.md`: Add threat-modeling prompt, architecture-comparison trigger, complexity discipline, and preserve the 6-stage claim ladder.
   - `references/research-evidence.md`: Restore the 10-step research workflow, 6 epistemic labels, contradiction/failure checks, and offline/online disclosure rules.
   - `references/decision-experiments.md`: Add 10-factor evaluation checklist, threshold-label discipline, and post-result integrity rule.
   - `references/creative-practice.md`: Add 6-step teaching loop and reusable everyday/technical exercises across all 10 practice domains.
   - `SKILL.md`: Keep concise as the master orchestrator; verify every reference link and add concise pointers for engine contract and epistemic labels.
3. **Harden and improve the Python knowledge library:**
   - Validate `book_id` against path traversal and unsafe characters before file operations.
   - Harden FTS5 `search()` for natural-language punctuation (hyphens, apostrophes, colons, unmatched quotes, parentheses) while keeping explicit FTS5 operators working.
   - Add `subject` filter to `BookLibrary.search()` and CLI (`--subject`).
   - Validate metadata edits (`title`/`author` non-empty, `publication_year` type, `subjects` list of strings).
   - Pre-validate missing source files before modifying any book in `reindex()`.
   - Detect orphaned `passages`/`passage_fts` rows in `check()`.
   - Enhance `ideaforge_knowledge/reasoning.py`'s `mechanism_diversity()` to flag near-duplicate lexical overlaps alongside exact duplicates (preserving all existing keys).
4. **Expand automated tests:**
   - Add knowledge-library tests for path-traversal rejection, FTS5 punctuation queries, `subject` filter, metadata validation, full-library `reindex()` pre-check, orphan detection, near-duplicate mechanism flagging, and CLI `--subject`.
   - Add `tests/test_skill_integrity.py` to check markdown links, `SKILL.md` paths, version consistency, benchmark paths, and absence of tracked private/ignored files.
5. **Re-execute the independent 8-challenge benchmark (`benchmark-results/v1.4/`):**
   - Execute all 8 challenges freshly under the completed v1.4 architecture (no template copying, no rubric changes, no invented evidence, no benchmark hacks in skill files).
   - Score strictly and honestly, compare against v1.3 (`271/320`) with response-level evidence for every delta.
6. **Complete documentation, release report, and GitHub publication:**
   - Write `benchmark-results/v1.4/v1.4-release-report.md`.
   - Update `README.md`, `CHANGELOG.md`, `tests/README.md`, and `library/README.md` (if needed).
   - Run full test suite + git ignore/secret/history checks, commit `feat: unified intelligence overhaul (v1.4.0)`, push safely to `origin/main`, and verify remote commit hash and clean worktree.
