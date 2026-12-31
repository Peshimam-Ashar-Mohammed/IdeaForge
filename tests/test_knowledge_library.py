import tempfile, unittest, zipfile
from unittest.mock import patch
from pathlib import Path
from ideaforge_knowledge.library import BookLibrary, BookMetadata, LibraryError, fetch
from ideaforge_knowledge.reasoning import IdeaMechanism, mechanism_diversity, retrieve_evidence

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
 def test_removal_requires_confirmation_and_reindex(self):
  self.add('item','Mechanism diversity and system constraints.'); self.assertEqual(self.lib.reindex(),1)
  with self.assertRaises(LibraryError): self.lib.remove('item')
  self.lib.remove('item',confirm=True); self.assertEqual(self.lib.books(),[])
 def test_checksum_detects_source_tampering(self):
  self.add('tamper','Original source passage with content.'); p=self.lib.sources/'tamper.txt'; p.write_text('changed source')
  self.assertTrue(any('checksum mismatch' in x for x in self.lib.check()))
 def test_retrieval_is_attributed_and_mechanism_duplicates_flagged(self):
  self.add('source','A ratchet permits motion in one direction and blocks reverse motion.')
  ev=retrieve_evidence(self.lib,'ratchet')[0]; self.assertEqual(ev['title'],'Source'); self.assertEqual(ev['page'],None); self.assertTrue(ev['source_url'])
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

if __name__=='__main__': unittest.main()
