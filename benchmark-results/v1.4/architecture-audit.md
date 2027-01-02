# IDEA FORGE v1.4 — Architecture Audit

**Scope:** Complete audit of the v1.3.0 baseline (`0d1f793c42d9ca0b983c0a0dcc8b7e86ecab722b`), the consolidated active reference structure, the offline Python knowledge library (`ideaforge_knowledge/`), the test suite, and the preserved benchmark history (`v1.1`–`v1.3`).

## 1. Structural Strengths Carried Forward

- Clear separation between prompt/reference guidance (`SKILL.md`, `references/`), optional offline knowledge library (`ideaforge_knowledge/`), tracked catalog/inventory metadata (`data/books/`), ignored local data (`library/`), and immutable benchmark specifications/history (`tests/benchmarks/`, `benchmark-results/`).
- Standard-library-first Python design (TXT, HTML, EPUB, SQLite FTS5) with `pypdf` kept strictly optional.
- Strong epistemic discipline: source attribution, checksums, duplicate detection, jurisdiction-specific rights notes, and refusal to fabricate evidence or claim permanent model training.
- Preserved historical benchmark results: v1.1 (`251/320`), v1.2 (`258/320`), v1.3 (`271/320`).

## 2. Weaknesses Identified in v1.3.0 (and Initial v1.4 Draft)

### A. Orchestration and Module Cohesion
- **v1.3:** 23 separate reference files with heavy conceptual overlap (e.g., `thinking-methods`, `problem-solving-methods`, `creative-cognition`, `novelty-hunter`, `opportunity-archaeology`, `innovation-frameworks`, `evaluation-methods`, `opportunity-prioritisation`, `research-and-curiosity`, `research-orchestration`, `first-principles-research`) and a ~600-line `SKILL.md`.
- **Initial v1.4 draft:** Correctly consolidated into `SKILL.md` (70 lines) + 9 active modules with v1.3 archived untouched under `references/archive/v1.3/`, **but over-compressed** several operational contracts:
  - Missing explicit **engine I/O interaction table** (inputs, outputs, consumers, activation trigger, challenge condition, stop condition).
  - Missing explicit separation across the seven artifact types (`Instructions`, `Methodologies`, `Knowledge`, `Retrieved evidence`, `Hypotheses`, `Experiments`, `Conclusions`).

### B. Creative Originality & Mechanism Discovery
- **v1.3 evidence:** Originality was `26/40` (−1 vs v1.2 `27/40`), repeatedly producing familiar patterns (change strips, queue balancing, WIP limits, conventional transfer design).
- **Initial v1.4 draft evidence:** Over-compression reduced Originality further (`24/40`, −2 vs v1.3). Listing the 12 discovery moves as single-line questions did not push reasoning past obvious operational practices.
- **Root cause:** Questions alone tell a model *what category* to consider without demanding causal-mechanism mutation, structural inversion, or anti-cosmetic filtering.

### C. Cross-Domain Transfer
- **v1.3 evidence:** Strong in Challenge 4 (`32/40` overall, +8 vs v1.2), thin outside Challenge 4.
- **Initial v1.4 draft evidence:** Regressed to `29/40` (−3 vs v1.3) because transfer lacked a reusable **structural-tension → source-domain** lookup and explicit scale/incentive/actor breakdown checks.
- **Root cause:** Without a domain-agnostic index keyed by *structural tension* (not topic keyword), an executing model defaults to domain-local habits unless the prompt explicitly demands outside domains.

### D. Design, Engineering, Research, Practice & Decisions
- `human-design.md` omitted explicit coverage of cognitive load, learning effort, adoption friction, beginner vs. expert trade-offs, and pointer to design-thinking practice exercises.
- `engineering-systems.md` lacked a concise threat-modeling prompt and explicit anti-overengineering/fashionable-tech check.
- `research-evidence.md` condensed the 10-step research workflow and epistemic labels (fact, reported claim, inference, hypothesis, speculation, unknown).
- `creative-practice.md` lacked the explicit 6-step teaching loop and progressive everyday + technical exercise patterns covering failure analysis and invention.
- `decision-experiments.md` lacked the explicit 10-factor evaluation checklist and post-result threshold-integrity rule.

### E. Knowledge Library (`ideaforge_knowledge/`)
Inspecting `library.py`, `cli.py`, and `reasoning.py` revealed concrete improvements beyond the initial v1.4 draft:
1. **Path-traversal guard missing on `book_id`:** `add_file()` builds `self.sources / f"{metadata.book_id}.{extension}"` and `self.extracted / f"{book_id}.json"` without validating `book_id` is a safe slug (no `/`, `\`, `..`, null bytes, or Windows drive separators).
2. **FTS5 punctuation/syntax fragility:** `search()` passes raw queries directly to `MATCH ?` when `exact_phrase=False`. Natural-language queries containing hyphens (`first-principles`), apostrophes (`don't`), colons (`error: timeout`), parentheses, or unmatched quotes raise `sqlite3.OperationalError` (`fts5: syntax error` or `no such column`).
3. **Missing `subject` filter and metadata validation:** `subjects` are stored in `books` but cannot be filtered in `search()` or CLI. `edit_metadata()` accepts empty/whitespace-only `title` or `author`, invalid `publication_year`, or non-list `subjects`.
4. **Partial `reindex()` failure risk:** When `reindex()` runs across the full library and a later book's source file is missing, earlier books are already reindexed before the error is raised. Pre-checking all target source paths prevents partial runs.
5. **Orphaned passage check in `check()`:** Verify no `passages` or `passage_fts` rows exist for missing `book_id` entries.
6. **Naive duplicate check in `reasoning.py`:** `mechanism_diversity()` only checks exact casefolded string equality, missing near-duplicate phrasings (e.g., `"email reminder"` vs `"scheduled email reminders"`). Add transparent lexical-overlap near-duplicate flagging without claiming semantic equivalence.

### F. Automated QA & Release Completeness
- No automated verification existed for skill markdown links, `SKILL.md` referenced paths, version consistency across files, benchmark file presence, or Git ignore/safety rules.
- `benchmark-results/v1.4/architecture-audit.md` and `benchmark-results/v1.4/v1.4-release-report.md` were missing.

## 3. Consolidation Decisions

| v1.3 Modules | v1.4 Active Destination | Decision |
|---|---|---|
| `SKILL.md` (~600 lines) | `SKILL.md` (concise orchestrator) | Keep lean; route to active references |
| `thinking-methods`, `problem-solving-methods`, `systems-thinking` | `reasoning-architecture.md` + `human-design.md` | Consolidated; v1.3 preserved in `references/archive/v1.3/` |
| `creative-cognition`, `novelty-hunter`, `opportunity-archaeology`, `innovation-frameworks`, `idea-genealogy`, `adversarial-innovation` | `opportunity-discovery.md` | Consolidated and strengthened for mechanism originality |
| `domain-transfer` | `domain-transfer.md` | Kept dedicated and strengthened with 11-step protocol + 18-domain structural index |
| `design-thinking`, `human-reality` | `human-design.md` | Consolidated and expanded behavioral/accessibility coverage |
| `engineering-mindset`, `design-patterns-and-principles`, `failure-intelligence` | `engineering-systems.md` | Consolidated with claim ladder, threat modeling & failure-first design |
| `research-and-curiosity`, `research-orchestration`, `first-principles-research` | `research-evidence.md` | Consolidated with 10-step research workflow & epistemic labels |
| `evaluation-methods`, `experiment-design`, `opportunity-prioritisation` | `decision-experiments.md` | Consolidated with 10-factor evaluation & threshold integrity |
| `creative-practice` | `creative-practice.md` | Kept dedicated with 6-step loop & 10 exercise domains |
| `book-knowledge-workflow` | `book-knowledge-workflow.md` | Kept dedicated for offline library workflow & rights |

No v1.3 module was deleted from history; all 23 v1.3 modules remain untouched in `references/archive/v1.3/`.
