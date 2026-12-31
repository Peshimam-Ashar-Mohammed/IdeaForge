from __future__ import annotations
import hashlib, json, re, shutil, sqlite3, urllib.request, urllib.error
from contextlib import contextmanager
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

class LibraryError(Exception): pass

@dataclass
class BookMetadata:
    book_id: str
    title: str
    author: str
    publisher: str = "Unknown"
    publication_year: int | None = None
    source_url: str = ""
    license_status: str = "Unknown; verify before use"
    format: str = "txt"
    subjects: list[str] | None = None
    acquisition_date: str = ""
    checksum_sha256: str = ""

@dataclass
class Passage:
    book_id: str
    title: str
    author: str
    chapter: str
    heading: str
    text: str
    source_url: str
    passage_id: int = 0

def sha256(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024), b''): h.update(block)
    return h.hexdigest()

def _clean(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip()

class BookLibrary:
    """Local SQLite FTS5 library. Sources are retained separately from extracted text."""
    MAX_BYTES=256*1024*1024
    def __init__(self, root: str|Path):
        self.root=Path(root); self.sources=self.root/'sources'; self.extracted=self.root/'extracted'; self.index_dir=self.root/'index'
        for d in (self.sources,self.extracted,self.index_dir): d.mkdir(parents=True,exist_ok=True)
        self.db=self.index_dir/'library.sqlite3'
        with self.connect() as c:
            c.executescript('''CREATE TABLE IF NOT EXISTS books(book_id TEXT PRIMARY KEY,title TEXT,author TEXT,publisher TEXT,publication_year INTEGER,source_url TEXT,license_status TEXT,format TEXT,subjects TEXT,acquisition_date TEXT,checksum_sha256 TEXT,source_path TEXT);
            CREATE VIRTUAL TABLE IF NOT EXISTS passage_fts USING fts5(book_id UNINDEXED,title,author,chapter,heading,text, tokenize='unicode61');''')
    @contextmanager
    def connect(self):
        c=sqlite3.connect(self.db,timeout=20); c.execute('PRAGMA foreign_keys=ON')
        try:
            yield c
            c.commit()
        except Exception:
            c.rollback(); raise
        finally: c.close()
    def books(self):
        with self.connect() as c: rows=c.execute('SELECT book_id,title,author,publisher,publication_year,source_url,license_status,format,subjects,acquisition_date,checksum_sha256 FROM books ORDER BY title').fetchall()
        return [dict(zip(('book_id','title','author','publisher','publication_year','source_url','license_status','format','subjects','acquisition_date','checksum_sha256'),r)) | {'subjects':json.loads(r[8] or '[]')} for r in rows]
    def add_file(self, path: str|Path, meta: BookMetadata):
        src=Path(path)
        if not src.is_file(): raise LibraryError(f'Source file does not exist: {src}')
        if src.stat().st_size==0: raise LibraryError('Empty source file')
        if src.stat().st_size>self.MAX_BYTES: raise LibraryError('Source exceeds 256 MiB safety limit')
        digest=sha256(src); ext=src.suffix.lower().lstrip('.') or meta.format.lower()
        if ext not in {'txt','html','htm','epub','pdf'}: raise LibraryError(f'Unsupported format: {ext}')
        with self.connect() as c:
            duplicate=c.execute('SELECT book_id FROM books WHERE checksum_sha256=?',(digest,)).fetchone()
            if duplicate: return duplicate[0]
        dest=self.sources/f'{meta.book_id}.{ext}'
        if src.resolve()!=dest.resolve(): shutil.copy2(src,dest)
        meta.format=ext; meta.checksum_sha256=digest; meta.acquisition_date=meta.acquisition_date or datetime.now(timezone.utc).date().isoformat()
        passages=self._extract(dest,meta)
        if not passages: raise LibraryError('No readable text found; scanned PDFs need OCR')
        with self.connect() as c:
            if c.execute('SELECT 1 FROM books WHERE book_id=?',(meta.book_id,)).fetchone(): raise LibraryError(f'Book id already exists: {meta.book_id}')
            c.execute('INSERT INTO books VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',(meta.book_id,meta.title,meta.author,meta.publisher,meta.publication_year,meta.source_url,meta.license_status,ext,json.dumps(meta.subjects or []),meta.acquisition_date,digest,str(dest.resolve())))
            c.executemany('INSERT INTO passage_fts(book_id,title,author,chapter,heading,text) VALUES(?,?,?,?,?,?)',[(meta.book_id,meta.title,meta.author,p[0],p[1],p[2]) for p in passages])
        out=self.extracted/f'{meta.book_id}.json'; out.write_text(json.dumps([{'chapter':p[0],'heading':p[1],'text':p[2]} for p in passages],ensure_ascii=False,indent=2),encoding='utf-8')
        return meta.book_id
    def _extract(self,path,meta):
        ext=path.suffix.lower()
        if ext=='.txt': raw=path.read_text(encoding='utf-8-sig',errors='replace')
        elif ext in ('.html','.htm'):
            from html.parser import HTMLParser
            class P(HTMLParser):
                def __init__(self): super().__init__(); self.parts=[]; self.skip=0
                def handle_starttag(self,t,a):
                    if t in ('script','style'): self.skip+=1
                    if t in ('p','h1','h2','h3','br','li'): self.parts.append('\n')
                def handle_endtag(self,t):
                    if t in ('script','style'): self.skip=max(0,self.skip-1)
                    if t in ('p','h1','h2','h3','li'): self.parts.append('\n')
                def handle_data(self,d):
                    if not self.skip: self.parts.append(d)
            p=P(); p.feed(path.read_text(encoding='utf-8-sig',errors='replace')); raw=''.join(p.parts)
        elif ext=='.epub':
            import zipfile
            from html.parser import HTMLParser
            class P(HTMLParser):
                def __init__(self): super().__init__(); self.parts=[]; self.skip=0
                def handle_starttag(self,t,a):
                    if t in ('script','style'): self.skip+=1
                    if t in ('p','h1','h2','h3','br','li'): self.parts.append('\n')
                def handle_endtag(self,t):
                    if t in ('script','style'): self.skip=max(0,self.skip-1)
                    if t in ('p','h1','h2','h3','li'): self.parts.append('\n')
                def handle_data(self,d):
                    if not self.skip: self.parts.append(d)
            with zipfile.ZipFile(path) as z:
                names=sorted(n for n in z.namelist() if n.lower().endswith(('.xhtml','.html','.htm')))
                raw='\n'.join((lambda p: (p.feed(z.read(n).decode('utf-8','replace')) or ''.join(p.parts)))(P()) for n in names)
        else:
            try:
                from pypdf import PdfReader
            except ImportError as e: raise LibraryError('PDF support requires pypdf; install requirements.txt') from e
            reader=PdfReader(str(path),strict=False); chunks=[]
            for i,page in enumerate(reader.pages,1): chunks.append(f'\n[Page {i}]\n'+(page.extract_text() or ''))
            raw='\n'.join(chunks)
        raw=raw.replace('\x00',''); lines=raw.splitlines()
        # Retain the original source and preserve all body text; remove only standard PG wrapper.
        if 'gutenberg' in meta.source_url.lower() or 'gutenberg.org' in meta.source_url.lower():
            start=next((i for i,x in enumerate(lines) if 'START OF THE PROJECT GUTENBERG' in x.upper()),None)
            end=next((i for i,x in enumerate(lines) if 'END OF THE PROJECT GUTENBERG' in x.upper()),None)
            if start is not None: lines=lines[start+1:]
            if end is not None and end < len(lines): lines=lines[:max(1,end-(start+1 if start is not None else 0))]
        result=[]; chapter='Front matter'; heading=''; buf=[]
        def flush():
            nonlocal buf
            t=_clean(' '.join(buf));
            if t:
                # Ensure long paragraphs remain retrievable in bounded passages.
                for i in range(0,len(t),4000): result.append((chapter,heading,t[i:i+4000]))
            buf=[]
        for line in lines:
            s=_clean(line)
            if not s: flush(); continue
            if re.match(r'^(chapter|book|part|section)\s+([\divxlc]+|\w+)',s,re.I) or (len(s)<100 and s.isupper() and len(s)>3):
                flush(); chapter=s[:200]; heading=s[:200]; continue
            buf.append(s)
        flush(); return result
    def search(self,query,limit=10,book_id=None):
        if not query or not query.strip(): raise LibraryError('Search query cannot be empty')
        limit=max(1,min(int(limit),100))
        sql='SELECT p.book_id,p.title,p.author,p.chapter,p.heading,p.text,b.source_url,p.rowid,bm25(passage_fts,0,5,2,3,2,1) rank FROM passage_fts p JOIN books b ON b.book_id=p.book_id WHERE passage_fts MATCH ?'
        args=[query]
        if book_id: sql+=' AND p.book_id=?'; args.append(book_id)
        sql+=' ORDER BY rank LIMIT ?'; args.append(limit)
        try:
            with self.connect() as c: rows=c.execute(sql,args).fetchall()
        except sqlite3.Error as e: raise LibraryError(f'Search failed: {e}') from e
        return [Passage(*r[:6],r[6],r[7]) for r in rows]
    def context(self,query,limit=5): return self.search(query,limit)
    def edit_metadata(self,book_id,**changes):
        allowed={'title','author','publisher','publication_year','source_url','license_status','subjects'}
        if not changes or set(changes)-allowed: raise LibraryError('Provide supported metadata fields only')
        values=[]; sets=[]
        for k,v in changes.items():
            if k=='subjects': v=json.dumps(v)
            sets.append(f'{k}=?'); values.append(v)
        values.append(book_id)
        with self.connect() as c:
            cur=c.execute(f"UPDATE books SET {','.join(sets)} WHERE book_id=?",values)
            if not cur.rowcount: raise LibraryError(f'Unknown book: {book_id}')
            if 'title' in changes or 'author' in changes:
                row=c.execute('SELECT title,author FROM books WHERE book_id=?',(book_id,)).fetchone()
                c.execute('UPDATE passage_fts SET title=?,author=? WHERE book_id=?',(row[0],row[1],book_id))
    def inspect(self,book_id):
        with self.connect() as c:
            row=c.execute('SELECT book_id,title,author,publisher,publication_year,source_url,license_status,format,subjects,acquisition_date,checksum_sha256,source_path FROM books WHERE book_id=?',(book_id,)).fetchone()
            if not row: raise LibraryError(f'Unknown book: {book_id}')
            count=c.execute('SELECT count(*) FROM passage_fts WHERE book_id=?',(book_id,)).fetchone()[0]
        return dict(zip(('book_id','title','author','publisher','publication_year','source_url','license_status','format','subjects','acquisition_date','checksum_sha256','source_path'),row)) | {'subjects':json.loads(row[8] or '[]'),'indexed_passages':count}
    def remove(self,book_id,confirm=False):
        if not confirm: raise LibraryError('Removal requires confirm=True')
        with self.connect() as c:
            row=c.execute('SELECT source_path FROM books WHERE book_id=?',(book_id,)).fetchone()
            if not row: raise LibraryError(f'Unknown book: {book_id}')
            c.execute('DELETE FROM passage_fts WHERE book_id=?',(book_id,)); c.execute('DELETE FROM books WHERE book_id=?',(book_id,))
        Path(row[0]).unlink(missing_ok=True); (self.extracted/f'{book_id}.json').unlink(missing_ok=True)
    def check(self):
        issues=[]
        with self.connect() as c:
            for bid,path,digest in c.execute('SELECT book_id,source_path,checksum_sha256 FROM books'):
                p=Path(path)
                if not p.exists(): issues.append(f'{bid}: missing source')
                elif sha256(p)!=digest: issues.append(f'{bid}: checksum mismatch')
                if not c.execute('SELECT 1 FROM passage_fts WHERE book_id=?',(bid,)).fetchone(): issues.append(f'{bid}: no indexed passages')
            try: c.execute("INSERT INTO passage_fts(passage_fts) VALUES('integrity-check')")
            except sqlite3.Error as e: issues.append(f'FTS integrity: {e}')
        return issues
    def reindex(self,book_id=None):
        with self.connect() as c:
            rows=c.execute('SELECT book_id,title,author,publisher,publication_year,source_url,license_status,format,subjects,acquisition_date,checksum_sha256,source_path FROM books'+(' WHERE book_id=?' if book_id else ''),([book_id] if book_id else [])).fetchall()
        for r in rows:
            meta=BookMetadata(r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],json.loads(r[8] or '[]'),r[9],r[10]); path=Path(r[11]); passages=self._extract(path,meta)
            with self.connect() as c:
                c.execute('DELETE FROM passage_fts WHERE book_id=?',(r[0],)); c.executemany('INSERT INTO passage_fts(book_id,title,author,chapter,heading,text) VALUES(?,?,?,?,?,?)',[(r[0],r[1],r[2],*p) for p in passages])
        return len(rows)

def fetch(url,dest,expected_sha256=None):
    parsed=urlparse(url)
    if parsed.scheme!='https' or parsed.hostname not in {'www.gutenberg.org','gutenberg.org','assets.openstax.org'}: raise LibraryError('Download URL must be HTTPS from an allowlisted publisher host')
    dest=Path(dest); dest.parent.mkdir(parents=True,exist_ok=True); part=dest.with_suffix(dest.suffix+'.part')
    offset=part.stat().st_size if part.exists() else 0
    req=urllib.request.Request(url,headers={'Range':f'bytes={offset}-'} if offset else {})
    try:
        with urllib.request.urlopen(req,timeout=30) as response:
            if urlparse(response.geturl()).hostname not in {'www.gutenberg.org','gutenberg.org','assets.openstax.org'}: raise LibraryError('Download redirected outside allowlist')
            if offset and response.status!=206: offset=0
            mode='ab' if offset else 'wb'; total=offset
            with part.open(mode) as f:
                while True:
                    block=response.read(1024*1024)
                    if not block: break
                    total+=len(block)
                    if total>BookLibrary.MAX_BYTES: raise LibraryError('Download exceeds 256 MiB safety limit')
                    f.write(block)
    except (urllib.error.URLError,TimeoutError,OSError) as e: raise LibraryError(f'Download failed; partial file kept for resume: {e}') from e
    digest=sha256(part)
    if expected_sha256 and digest.lower()!=expected_sha256.lower(): raise LibraryError('Downloaded checksum does not match expected SHA-256')
    part.replace(dest); return digest
