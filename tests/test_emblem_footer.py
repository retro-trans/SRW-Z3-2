import json,unittest
from tools import emblem_footer as F,ui_hook as H
from tools.common import ROOT

class EmblemFooter(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.elf=H.PREPARED.read_bytes()
 def test_native_owned_and_unowned_construction(self):
  for row in F.rows():
   for owned in (False,True):
    with self.subTest(emblem=row['name'],owned=owned):
     raw,_=F.native(self.elf,row['index'],owned)
     expected=row['need']['jp']+('\n'+row['effect']['jp']if owned else'')
     self.assertEqual(raw.decode('utf8'),expected)
 def test_invalid_native_selector_is_blank(self):
  for index in (5,65535):self.assertEqual(F.native(self.elf,index,True)[0],b'')
 def test_obtained_composite_misses_previous_drawer(self):
  base=ROOT/'work/output/builds/0.5.61';b=json.loads((base/'build.json').read_text('utf8'));elf=(base/'EBOOT.BIN').read_bytes();hook=b['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes'])
  for row in F.rows():
   with self.subTest(emblem=row['name']):
    raw,_=F.native(elf,row['index'],True);key=H.utf8_key(raw,elf)
    # A miss preserves the original input pointer, rather than returning NULL.
    self.assertEqual(runner.run(key+b'\0',high=0)[0],0x50000000)
 def test_both_input_encodings_share_the_same_complete_text(self):
  b=json.loads((ROOT/'work/output/builds/0.5.61/build.json').read_text('utf8'))
  rows=F.hook_entries(self.elf,b['mapping'])
  self.assertEqual(len(rows),10)
  self.assertEqual(sum(r['english'].count(b'\n') for r in rows),5)

if __name__=='__main__':unittest.main()
