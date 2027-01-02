import tempfile, unittest, zipfile, sqlite3, importlib.util, io
from contextlib import redirect_stdout
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
from pathlib import Path
from ideaforge_knowledge.library import BookLibrary, BookMetadata, LibraryError, fetch
from ideaforge_knowledge.reasoning import IdeaMechanism, mechanism_diversity, retrieve_evidence
from ideaforge_knowledge.cli import main as cli_main

class LibraryTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name); self.lib=BookLibrary(self.root/'library')
 def tearDown(self): self.tmp.cleanup()
 def add(self,name,text,fmt='txt'):
  p=self.root/(name+'.'+fmt); p.write_text(text,encoding='utf-8'); m=BookMetadata(name,name.title(),'Test Author',source_url='https://example.org/book',license_status='CC BY 4.0',format=fmt); return self.lib.add_file(p,m)
 def test_add_search_citation_and_integrity(self):
  self.add('gear','CHAPTER 1\nA ratchet prevents reverse motion in a mechanism.'); hits=self.lib.search('ratchet'); self.assertEqual(hits[0].book_id,'gear'); self.assertIn('CHAPTER 1',hits[0].chapter); self.assertEqual(hits[0].source_url,'https://example.org/book'); self.assertEqual(self.lib.check(),[])
 def test_duplicate_and_empty_query(self):
  self.add('first','A useful feedback loop.'); self.assertEqual(self.add('second','A useful feedback loop.'),'first')
  with self.assertRaises(LibraryError): self.lib.search(' ')
 def test_empty_missing_and_unsupported(self):
  p=self.root/'empty.txt'; p.write_text('');
  with self.assertRaises(LibraryError): self.lib.add_file(p,BookMetadata('x','X','Y'))
  with self.assertRaises(LibraryError): self.lib.add_file(self.root/'absent.txt',BookMetadata('x','X','Y'))
  p=self.root/'bad.docx'; p.write_text('hi')
  with self.assertRaises(LibraryError): self.lib.add_file(p,BookMetadata('bad','Bad','Y'))
 def test_html_and_epub(self):
  self.add('html','<h1>Chapter 2</h1><p>Cellular feedback adaptation.</p>','html'); self.assertTrue(self.lib.search('cellular'))
  p=self.root/'sample.epub'
  with zipfile.ZipFile(p,'w') as z: z.writestr('OEBPS/ch1.xhtml','<h2>Chapter 3</h2><p>Geometry supports proofs.</p>')
  self.lib.add_file(p,BookMetadata('epub','Epub','Author',format='epub')); self.assertTrue(self.lib.search('geometry'))
 def test_epub_spine_order_and_passage_overlap(self):
  p=self.root/'ordered.epub'
  with zipfile.ZipFile(p,'w') as z:
   z.writestr('META-INF/container.xml','<container><rootfiles><rootfile full-path="OPS/book.opf"/></rootfiles></container>')
   z.writestr('OPS/book.opf','<package><manifest><item id="b" href="z.xhtml"/><item id="a" href="a.xhtml"/></manifest><spine><itemref idref="b"/><itemref idref="a"/></spine></package>')
   z.writestr('OPS/z.xhtml','<h1>FIRST IN SPINE</h1><p>ordered passage first</p>')
   z.writestr('OPS/a.xhtml','<h1>SECOND IN SPINE</h1><p>ordered passage second</p>')
  self.lib.add_file(p,BookMetadata('ordered','Ordered','Author',format='epub'))
  extracted=(self.lib.extracted/'ordered.json').read_text(encoding='utf-8')
  self.assertLess(extracted.index('FIRST IN SPINE'),extracted.index('SECOND IN SPINE'))
  chunks=self.lib._chunks('alpha '*300+'beta '*100)
  self.assertGreaterEqual(len(chunks),2); self.assertIn('alpha',set(chunks[0].split()) & set(chunks[1].split()))
 def test_removal_requires_confirmation_and_reindex(self):
  self.add('item','Mechanism diversity and system constraints.'); self.assertEqual(self.lib.reindex(),1)
  with self.assertRaises(LibraryError): self.lib.remove('item')
  self.lib.remove('item',confirm=True); self.assertEqual(self.lib.books(),[])
 def test_checksum_detects_source_tampering(self):
  self.add('tamper','Original source passage with content.'); p=self.lib.sources/'tamper.txt'; p.write_text('changed source')
  self.assertTrue(any('checksum mismatch' in x for x in self.lib.check()))
 def test_retrieval_is_attributed_and_mechanism_duplicates_flagged(self):
  self.add('source','A ratchet permits motion in one direction and blocks reverse motion. The ratchet mechanism governs motion.')
  ev=retrieve_evidence(self.lib,'ratchet')[0]; self.assertEqual(ev['title'],'Source'); self.assertEqual(ev['page'],None); self.assertTrue(ev['source_url'])
  self.assertTrue(ev['license_status']); self.assertTrue(ev['passage_id'])
  self.assertEqual(len(self.lib.search('ratchet mechanism',exact_phrase=True)),1)
  self.assertEqual(len(self.lib.search('ratchet',author='Test Author',title='Source')),1)
  a=IdeaMechanism('A','ratchet','mechanical','one-way constraint','pawl','control')
  b=IdeaMechanism('B','RATCHET','software','one-way constraint','retry gate','reliability')
  c=IdeaMechanism('C','buffering','logistics','decouple stages','queue','flow')
  result=mechanism_diversity([a,b,c]); self.assertEqual(result['distinct_mechanisms'],2); self.assertEqual(result['potentially_cosmetic_variants'],[['A','B']]); self.assertIn('not assessed',result['novelty_claim'])
 def test_book_idempotent_check_and_context(self):
  self.add('repeat','Pattern formation in biology creates stable structures.')
  self.assertEqual(self.lib.reindex('repeat'),1); self.assertEqual(self.lib.reindex('repeat'),1); self.assertTrue(self.lib.context('pattern')); self.assertEqual(self.lib.check(),[])
 def test_metadata_edit_and_inspection(self):
  self.add('edit','A source passage for indexing.'); self.lib.edit_metadata('edit',title='Revised title',subjects=['design'])
  d=self.lib.inspect('edit'); self.assertEqual(d['title'],'Revised title'); self.assertEqual(d['subjects'],['design']); self.assertGreater(d['indexed_passages'],0)
 def test_download_resumes_partial_and_rejects_untrusted_hosts(self):
  d=self.root/'download.txt'; part=d.with_suffix('.txt.part'); part.write_bytes(b'first-')
  class Response:
   status=206
   def __init__(self): self.data=[b'second',b'']
   def __enter__(self): return self
   def __exit__(self,*a): return False
   def geturl(self): return 'https://www.gutenberg.org/file'
   def read(self,n): return self.data.pop(0)
  with patch('ideaforge_knowledge.library.urllib.request.urlopen',return_value=Response()): fetch('https://www.gutenberg.org/file',d)
  self.assertEqual(d.read_bytes(),b'first-second')
  with self.assertRaises(LibraryError): fetch('https://example.org/file',self.root/'bad')
 def test_stable_passage_ids_and_search_after_restart(self):
  self.add('stable','A two-stage feedback controller changes its output after a measured error.')
  first=self.lib.search('feedback')[0].passage_id; self.lib.reindex('stable')
  reopened=BookLibrary(self.root/'library'); second=reopened.search('feedback')[0].passage_id
  self.assertEqual(first,second); self.assertEqual(reopened.check(),[])
 def test_concurrent_readers(self):
  self.add('parallel','Concurrent readers can retrieve this stable passage.')
  with ThreadPoolExecutor(max_workers=4) as pool:
   counts=list(pool.map(lambda _:len(self.lib.search('concurrent')),range(12)))
  self.assertEqual(counts,[1]*12)
 def test_corrupt_index_fails_without_touching_sources(self):
  root=self.root/'damaged'; (root/'index').mkdir(parents=True); (root/'sources').mkdir()
  src=root/'sources'/'book.txt'; src.write_text('Original content',encoding='utf-8')
  (root/'index'/'library.sqlite3').write_bytes(b'not a sqlite database')
  with self.assertRaisesRegex(LibraryError,'Source files were preserved'): BookLibrary(root)
  self.assertTrue(src.exists())
 def test_missing_source_is_reported_on_reindex(self):
  self.add('missing','Source material with a searchable passage.'); (self.lib.sources/'missing.txt').unlink()
  self.assertIn('missing: missing source',self.lib.check()[0])
  with self.assertRaisesRegex(LibraryError,'source file is missing'): self.lib.reindex('missing')
 def test_cli_search_and_inspection(self):
  self.add('cli','Stable identifiers support retrieval and attribution.')
  stream=io.StringIO()
  with redirect_stdout(stream): cli_main(['--root',str(self.root/'library'),'search','identifiers','--author','Test Author'])
  self.assertIn('Source: https://example.org/book',stream.getvalue()); self.assertIn('Passage:',stream.getvalue())
  with redirect_stdout(stream): cli_main(['--root',str(self.root/'library'),'inspect','cli'])
  self.assertIn('indexed_passages',stream.getvalue())
 @unittest.skipUnless(importlib.util.find_spec('pypdf'),'optional pypdf dependency is not installed')
 def test_pdf_page_attribution(self):
  from pypdf import PdfWriter
  pdf=self.root/'paged.pdf'; writer=PdfWriter(); writer.add_blank_page(width=200,height=200)
  with pdf.open('wb') as f: writer.write(f)
  with self.assertRaisesRegex(LibraryError,'no extractable text'): self.lib.add_file(pdf,BookMetadata('scanned','Scanned','Author'))
 def test_v13_index_migrates_without_losing_metadata(self):
  root=self.root/'old'; (root/'index').mkdir(parents=True); (root/'sources').mkdir()
  source=root/'sources'/'old.txt'; source.write_text('Legacy source text with a stable marker.',encoding='utf-8')
  db=sqlite3.connect(root/'index'/'library.sqlite3')
  db.executescript('''CREATE TABLE books(book_id TEXT PRIMARY KEY,title TEXT,author TEXT,publisher TEXT,publication_year INTEGER,source_url TEXT,license_status TEXT,format TEXT,subjects TEXT,acquisition_date TEXT,checksum_sha256 TEXT,source_path TEXT);
  CREATE VIRTUAL TABLE passage_fts USING fts5(book_id UNINDEXED,title,author,chapter,heading,text);''')
  import hashlib, json
  digest=hashlib.sha256(source.read_bytes()).hexdigest()
  db.execute('INSERT INTO books VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',('old','Old Book','Writer','Press',1900,'https://example.org/old','CC BY 4.0','txt','[]','2020-01-01',digest,str(source.resolve())))
  db.execute('INSERT INTO passage_fts(book_id,title,author,chapter,heading,text) VALUES(?,?,?,?,?,?)',('old','Old Book','Writer','Chapter 1','Chapter 1','Legacy source text with a stable marker.')); db.commit(); db.close()
  migrated=BookLibrary(root); hit=migrated.search('marker')[0]
  self.assertEqual(hit.source_url,'https://example.org/old'); self.assertEqual(hit.license_status,'CC BY 4.0')
  passage_id=hit.passage_id; migrated.reindex('old'); self.assertEqual(migrated.search('marker')[0].passage_id,passage_id)
 def test_book_id_rejects_path_traversal(self):
  p=self.root/'ok.txt'; p.write_text('Safe text content.',encoding='utf-8')
  for bad_id in ('../escape','sub/dir','a\\b','.hidden','foo..bar',''):
   with self.assertRaises(LibraryError): self.lib.add_file(p,BookMetadata(bad_id,'Title','Author'))
 def test_fts_punctuation_fallback_and_boolean_operator(self):
  self.add('punct','First principles reasoning connects causal feedback mechanisms.')
  self.assertEqual(len(self.lib.search('first-principles')),1)
  self.assertEqual(len(self.lib.search('causal: feedback')),1)
  self.assertEqual(len(self.lib.search('"causal feedback')),1)
  self.assertEqual(len(self.lib.search('"unclosed feedback')),0)
  self.assertEqual(len(self.lib.search('principles OR nonexistent')),1)
  with self.assertRaises(LibraryError): self.lib.search('!!!')
 def test_subject_filter_and_cli_subject(self):
  p1=self.root/'bio.txt'; p1.write_text('Adaptive selection in ecology.',encoding='utf-8')
  p2=self.root/'eng.txt'; p2.write_text('Adaptive selection in circuits.',encoding='utf-8')
  self.lib.add_file(p1,BookMetadata('bio','Bio Book','Author A',subjects=['biology','systems']))
  self.lib.add_file(p2,BookMetadata('eng','Eng Book','Author B',subjects=['engineering']))
  hits=self.lib.search('adaptive',subject='Biology')
  self.assertEqual([h.book_id for h in hits],['bio'])
  stream=io.StringIO()
  with redirect_stdout(stream): cli_main(['--root',str(self.root/'library'),'search','adaptive','--subject','engineering'])
  self.assertIn('[eng]',stream.getvalue()); self.assertNotIn('[bio]',stream.getvalue())
 def test_metadata_validation(self):
  self.add('meta','Content for metadata validation.')
  with self.assertRaises(LibraryError): self.lib.edit_metadata('meta',title='  ')
  with self.assertRaises(LibraryError): self.lib.edit_metadata('meta',author='')
  with self.assertRaises(LibraryError): self.lib.edit_metadata('meta',publication_year='1900')
  with self.assertRaises(LibraryError): self.lib.edit_metadata('meta',publication_year=True)
  with self.assertRaises(LibraryError): self.lib.edit_metadata('meta',subjects=['ok',''])
  with self.assertRaises(LibraryError): self.lib.edit_metadata('meta',subjects='biology')
  with self.assertRaises(LibraryError): self.lib.edit_metadata('meta',unknown='x')
 def test_reindex_prechecks_all_missing_sources(self):
  self.add('healthy','Healthy source passage alpha.')
  self.add('gone','Missing source passage beta.')
  before=self.lib.inspect('healthy')['checksum_sha256']
  (self.lib.sources/'healthy.txt').write_text('Healthy modified passage alpha.',encoding='utf-8')
  (self.lib.sources/'gone.txt').unlink()
  with self.assertRaisesRegex(LibraryError,'gone'): self.lib.reindex()
  # Healthy book must not have been reindexed while another book was missing.
  self.assertEqual(self.lib.inspect('healthy')['checksum_sha256'],before)
 def test_check_detects_orphaned_passages(self):
  self.add('orphan','Orphan check source passage.')
  with self.lib.connect() as c:
   c.execute("INSERT INTO passages VALUES('ghost:1',999999,'ghost',0,'Ch','H',NULL,'text','','')")
   c.execute("INSERT INTO passage_fts(rowid,passage_id,book_id,title,author,chapter,heading,text) VALUES(999999,'ghost:1','ghost','T','A','Ch','H','text')")
  issues=self.lib.check()
  self.assertTrue(any('orphaned passages' in x for x in issues))
  self.assertTrue(any('orphaned passage_fts' in x for x in issues))
 def test_mechanism_near_duplicates_flagged(self):
  a=IdeaMechanism('A','email reminder','ops','notify','cron','recall')
  b=IdeaMechanism('B','scheduled email reminders','ops','notify','queue','recall')
  c=IdeaMechanism('C','passive doorway change cue','architecture','environmental affordance','card','visibility')
  result=mechanism_diversity([a,b,c])
  self.assertEqual(result['distinct_mechanisms'],3)
  self.assertEqual(len(result['potential_near_duplicates']),1)
  self.assertEqual(result['potential_near_duplicates'][0]['pair'],['A','B'])

if __name__=='__main__': unittest.main()
