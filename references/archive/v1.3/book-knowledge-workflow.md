# Book Knowledge Workflow

Use the offline IdeaForge library when it is available (`python -m ideaforge_knowledge search "terms"`). Retrieve relevant passages before making source-based claims. Cite only returned title, author, chapter/heading and URL; page is unknown unless extraction actually returns page markers. No hit means no source citation.

Separate **source evidence** (faithful summary), **interpretation** (possible implication), **cross-domain inference** (transfer with source domain, principle, mechanism, target adaptation, analogy limit and safety), and **new proposal** (unvalidated). Keep quotations brief. Historical sources can document a concept but do not establish current best practice or safety.

For idea sets, record each proposal's mechanism, source/target domain, operating principle, implementation and user benefit. Count distinct causal mechanisms, not labels or settings. Duplicate mechanism groups are candidates for removal or rework. This check cannot establish worldwide novelty; say “potentially novel” only after a reasonable scoped search.

For experiments, label evidence, assumptions, unknowns and proposed thresholds separately. Define baseline, outcome measure, success threshold, failure condition and ethical/safety boundary before a trial. Do not report a proposal or retrieval as measured validation.

Library operations: `python -m ideaforge_knowledge list`, `search`, `add`, `fetch`, `check`, `reindex`, and `remove --confirm`. Sources, extracted text and SQLite index live separately under ignored `library/`. The tracked `data/books/catalog.json` is a discovery and rights record, not proof that a book is downloaded. Verify `list` and `check` before claiming availability. Rights are jurisdiction-specific. Do not ingest sources that require permission for LLM use until permission is obtained.
