# Book Knowledge Workflow

Use the offline library when relevant material is actually indexed. Its CLI supports `list`, `inspect`, metadata-filtered `search` (`--book-id`, `--author`, `--title`, `--subject`), exact-phrase search (`--exact-phrase`), `add`, `fetch`, `edit`, `check`, `reindex`, and confirmed `remove`. Natural-language punctuation in queries is safely handled without breaking explicit FTS5 operators (`AND`, `OR`, `NOT`, `NEAR`, prefix `*`, quoted phrases).

## Source-aware use

Every retrieved passage has a stable passage ID, book/source ID, title, author, chapter/heading, optional extracted page, original URL and rights metadata. Cite only these returned fields. If no relevant passage is returned, do not invent a source. When using several sources, state agreement, disagreement, differing assumptions and missing evidence rather than blending them into a single attributed conclusion.

Separate:

1. **Source statement:** a concise faithful description of what the passage says.
2. **Interpretation:** what that may imply, with the reasoning step visible.
3. **Cross-domain hypothesis:** source mechanism, source conditions, target adaptation, analogy break and disconfirming test.
4. **New proposal:** an unvalidated idea.

Historical books can illuminate mechanisms and context; they do not establish current practice, law, safety, technology or market conditions. Keep quotations brief. Do not fabricate page numbers or call retrieval experimental validation.

## Library integrity and rights

Original files, extracted passage JSON and SQLite index are separate under ignored `library/`. `data/books/catalog.json` lists candidates; `acquired-inventory.json` records actually acquired sources, rights notes, acquisition date and checksum. Verify current local availability with `list`, `inspect` and `check`. Run `reindex` after a deliberate source or extraction change. Duplicate imports return the existing book ID when checksums match. Removal requires explicit confirmation.

Rights are jurisdiction-specific. Keep the source notice and check applicable local law. Do not acquire material without permission. The catalog records candidates that were not acquired and why. Never commit source text, extracted passages, local indexes or private material.
