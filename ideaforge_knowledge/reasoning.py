"""Evidence and diversity helpers; neither claims validation or global novelty."""
from dataclasses import dataclass
from .library import BookLibrary

@dataclass
class IdeaMechanism:
    label: str
    mechanism: str
    domain: str
    operating_principle: str
    implementation: str
    user_benefit: str

def mechanism_diversity(items: list[IdeaMechanism]) -> dict:
    groups=[]; used=set()
    for i,x in enumerate(items):
        if i in used: continue
        key=x.mechanism.casefold().strip()
        group=[j for j in range(i,len(items)) if items[j].mechanism.casefold().strip()==key]
        used.update(group); groups.append([items[j].label for j in group])
    return {'idea_count':len(items),'distinct_mechanisms':len(groups),'mechanism_groups':groups,'potentially_cosmetic_variants':[g for g in groups if len(g)>1],'novelty_claim':'not assessed; search existing solutions before claiming potentially novel'}

def retrieve_evidence(library: BookLibrary, question: str, limit: int=5) -> list[dict]:
    return [{'type':'source passage','book_id':p.book_id,'title':p.title,'author':p.author,'chapter':p.chapter,'heading':p.heading,'text':p.text,'source_url':p.source_url,'page':None} for p in library.context(question,limit)]

def transfer_template(source_domain, principle, mechanism, target_domain, adaptation, analogy_limit, safety, experiment):
    return {'source_domain':source_domain,'governing_principle':principle,'mechanism':mechanism,'target_domain':target_domain,'proposed_transfer':adaptation,'analogy_limit':analogy_limit,'safety_implications':safety,'validation_experiment':experiment,'status':'hypothesis; not validated'}
