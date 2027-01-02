import argparse, json
from pathlib import Path
from .library import BookLibrary, BookMetadata, LibraryError, fetch

def main(argv=None):
    p=argparse.ArgumentParser(prog='ideaforge-library'); p.add_argument('--root',default='library'); sub=p.add_subparsers(dest='cmd',required=True)
    sub.add_parser('list'); q=sub.add_parser('add'); q.add_argument('file'); q.add_argument('--id',required=True); q.add_argument('--title',required=True); q.add_argument('--author',required=True); q.add_argument('--publisher',default='Unknown'); q.add_argument('--year',type=int); q.add_argument('--url',default=''); q.add_argument('--license',default='Unknown; verify before use'); q.add_argument('--subjects',default='')
    q=sub.add_parser('fetch'); q.add_argument('url'); q.add_argument('dest'); q.add_argument('--sha256')
    q=sub.add_parser('search'); q.add_argument('query'); q.add_argument('--limit',type=int,default=10); q.add_argument('--book-id'); q.add_argument('--author'); q.add_argument('--title'); q.add_argument('--subject'); q.add_argument('--exact-phrase',action='store_true')
    q=sub.add_parser('check'); sub.add_parser('reindex'); q=sub.add_parser('remove'); q.add_argument('book_id'); q.add_argument('--confirm',action='store_true')
    q=sub.add_parser('inspect'); q.add_argument('book_id')
    q=sub.add_parser('edit'); q.add_argument('book_id'); q.add_argument('--title'); q.add_argument('--author'); q.add_argument('--publisher'); q.add_argument('--year',type=int); q.add_argument('--url'); q.add_argument('--license'); q.add_argument('--subjects')
    a=p.parse_args(argv); lib=BookLibrary(a.root)
    try:
        if a.cmd=='list': print(json.dumps(lib.books(),indent=2,ensure_ascii=False))
        elif a.cmd=='add':
            m=BookMetadata(a.id,a.title,a.author,a.publisher,a.year,a.url,a.license,Path(a.file).suffix.lstrip('.'),[x for x in a.subjects.split(',') if x]); print(lib.add_file(a.file,m))
        elif a.cmd=='fetch': print(fetch(a.url,a.dest,a.sha256))
        elif a.cmd=='search':
            for x in lib.search(a.query,a.limit,a.book_id,a.author,a.title,a.exact_phrase,a.subject): print(f'[{x.book_id}] {x.title} — {x.author} / {x.chapter} / {x.heading} / page {x.page_number or "unknown"}\n{x.text}\nSource: {x.source_url}\nRights: {x.license_status}\nPassage: {x.passage_id}\n')
        elif a.cmd=='check':
            issues=lib.check(); print('OK' if not issues else '\n'.join(issues)); return bool(issues)
        elif a.cmd=='reindex': print(f'Reindexed {lib.reindex()} book(s)')
        elif a.cmd=='remove': lib.remove(a.book_id,a.confirm); print('Removed')
        elif a.cmd=='inspect': print(json.dumps(lib.inspect(a.book_id),indent=2,ensure_ascii=False))
        elif a.cmd=='edit':
            changes={k:v for k,v in {'title':a.title,'author':a.author,'publisher':a.publisher,'publication_year':a.year,'source_url':a.url,'license_status':a.license,'subjects':a.subjects.split(',') if a.subjects is not None else None}.items() if v is not None}
            lib.edit_metadata(a.book_id,**changes); print(json.dumps(lib.inspect(a.book_id),indent=2,ensure_ascii=False))
    except LibraryError as e: p.exit(2,f'error: {e}\n')
    return 0
