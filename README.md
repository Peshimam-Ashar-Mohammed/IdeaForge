# IDEA FORGE

**Version 1.4.0** — adaptive creative thinking, research, design, engineering, learning and problem-solving guidance.

IDEA FORGE is a prompt-and-reference skill supported by an optional offline book library. It guides reasoning in a session; it is not a standalone application or permanently trained model. It helps users understand problems, discover opportunities, explore mechanisms, assess evidence and turn promising directions into practical next steps.

## What it does

- Routes only relevant reasoning capabilities for a task.
- Looks beyond conventional product changes, including eliminating tasks and changing ownership, incentives, information, timing and environment.
- Compares ideas by causal mechanism rather than labels or interface.
- Transfers mechanisms across domains with conditions, limits and disconfirming tests.
- Considers users, accessibility, trust, systems effects and engineering failures.
- Separates source evidence, measured evidence, inference, hypothesis and proposal.
- Designs small, safe experiments without inventing thresholds or results.
- Offers practical exercises when the user wants to learn.

## Use

Give the outcome you want, relevant context, hard constraints and what you already tried. For current or external claims, research should be performed when suitable tools are available. If it was not performed, the answer should say so and avoid unsupported claims about novelty, performance, law or markets.

## Project map

- [`SKILL.md`](SKILL.md) — active orchestration and behavior.
- [`references/README.md`](references/README.md) — routed module map and archive notes.
- [`ideaforge_knowledge/`](ideaforge_knowledge/) — local ingestion, stable passage identity and SQLite FTS5 search.
- [`data/books/`](data/books/catalog.json) — source catalog, acquired inventory/checksums and unavailable-source notes.
- [`tests/README.md`](tests/README.md) — benchmark and software-test index.
- [`tests/benchmarks/`](tests/benchmarks/) — unchanged benchmark specifications.
- [`benchmark-results/`](benchmark-results/) — historical and versioned responses/evaluations.
- [`CHANGELOG.md`](CHANGELOG.md) — version history.

## Creative intelligence benchmark

The Creative Intelligence Benchmark v1.0 result is **279/320 for v1.4**, Exceptional benchmark performance (unchanged band 272–320), compared against historical scores v1.1 **251/320**, v1.2 **258/320**, and v1.3 **271/320** (Advanced band 224–271). See [`benchmark-results/v1.4/final-evaluation.md`](benchmark-results/v1.4/final-evaluation.md) and [`v1.4-release-report.md`](benchmark-results/v1.4/v1.4-release-report.md) for full details, regressions, and self-evaluation caveats. These are evaluations of written responses, not scientific measurements of intelligence or evidence that ideas work.

The three benchmark suites in `tests/README.md` have different prompts and rubrics. Do not combine their scores or substitute the idea-comparison scorecard for a benchmark rubric.

## Local book library

Python 3.10+ is required. TXT, HTML, EPUB and SQLite FTS5 use the standard library; install `requirements.txt` for optional PDF text extraction. Source files, extracted text and local SQLite indexes live separately under `library/` and are Git-ignored. The tracked catalog is not evidence a book is present; use `list`, `inspect` and `check` to verify local state. Rights are jurisdiction-specific. Do not acquire sources without permission.

```powershell
python -m ideaforge_knowledge --root library list
python -m ideaforge_knowledge --root library search "natural selection" --author Darwin --subject biology --exact-phrase
python -m ideaforge_knowledge --root library inspect pg-1228
python -m ideaforge_knowledge --root library check
```

See [`references/book-knowledge-workflow.md`](references/book-knowledge-workflow.md) for attribution, source comparison and evidence limits. The library does not add a cloud or vector-search dependency.

## Development checks

Run the automated suite with:

```powershell
python -m unittest discover -s tests -v
```

The tests document optional dependency skips. Do not describe an unrun PDF/OCR path as verified.

## Versioning

For a release, inspect the worktree, preserve historical results, review the complete diff and ignore rules, run the applicable tests, commit, push only when the remote can be safely fast-forwarded, and verify the remote commit. See [`CHANGELOG.md`](CHANGELOG.md).
