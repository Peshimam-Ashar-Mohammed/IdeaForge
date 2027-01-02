"""Evidence and diversity helpers; neither claims validation or global novelty."""
from dataclasses import dataclass
import re
from .library import BookLibrary

_STOPWORDS = frozenset({
    "a", "an", "and", "by", "for", "from", "in", "into", "of", "on", "or",
    "the", "to", "via", "with", "use", "using", "send", "make", "add",
})


def _content_tokens(text: str) -> set[str]:
    tokens = set()
    for word in re.findall(r"[a-z0-9]+", text.casefold()):
        if word in _STOPWORDS:
            continue
        if len(word) > 4 and word.endswith("s") and not word.endswith("ss"):
            word = word[:-1]
        tokens.add(word)
    return tokens


@dataclass
class IdeaMechanism:
    label: str
    mechanism: str
    domain: str
    operating_principle: str
    implementation: str
    user_benefit: str


def mechanism_diversity(items: list[IdeaMechanism], near_duplicate_threshold: float = 0.6) -> dict:
    groups = []
    used = set()
    for i, x in enumerate(items):
        if i in used:
            continue
        key = x.mechanism.casefold().strip()
        group = [j for j in range(i, len(items)) if items[j].mechanism.casefold().strip() == key]
        used.update(group)
        groups.append([items[j].label for j in group])

    near_duplicates = []
    token_sets = [_content_tokens(x.mechanism) for x in items]
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i].mechanism.casefold().strip() == items[j].mechanism.casefold().strip():
                continue
            a, b = token_sets[i], token_sets[j]
            if not a or not b:
                continue
            overlap = len(a & b) / len(a | b)
            if overlap >= near_duplicate_threshold:
                near_duplicates.append({
                    "pair": [items[i].label, items[j].label],
                    "lexical_overlap": round(overlap, 2),
                })

    return {
        "idea_count": len(items),
        "distinct_mechanisms": len(groups),
        "mechanism_groups": groups,
        "potentially_cosmetic_variants": [g for g in groups if len(g) > 1],
        "potential_near_duplicates": near_duplicates,
        "novelty_claim": "not assessed; search existing solutions before claiming potentially novel",
    }


def retrieve_evidence(library: BookLibrary, question: str, limit: int = 5, **filters) -> list[dict]:
    return [
        {
            "type": "source passage",
            "book_id": p.book_id,
            "title": p.title,
            "author": p.author,
            "chapter": p.chapter,
            "heading": p.heading,
            "text": p.text,
            "source_url": p.source_url,
            "license_status": p.license_status,
            "passage_id": p.passage_id,
            "page": p.page_number,
        }
        for p in library.context(question, limit, **filters)
    ]


def transfer_template(source_domain, principle, mechanism, target_domain, adaptation, analogy_limit, safety, experiment):
    return {
        "source_domain": source_domain,
        "governing_principle": principle,
        "mechanism": mechanism,
        "target_domain": target_domain,
        "proposed_transfer": adaptation,
        "analogy_limit": analogy_limit,
        "safety_implications": safety,
        "validation_experiment": experiment,
        "status": "hypothesis; not validated",
    }
