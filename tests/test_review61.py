import struct,unittest
from tools import battle_layout as B,ui_catalog as U,ui_layout_text as UI,review61_layout as R
from tools.common import sha256

class BoundLinePitch(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.source=B.source();cls.at=0x9a2a4
  row=next(r for r in U.fssa_strings(cls.source)if cls.at in r['widget_offsets'])
  cls.edit=dict(widget_offset=cls.at,source_sha256=sha256(row['raw']),source_widget_sha256=sha256(cls.source[cls.at:cls.at+32]))
 def test_pitch_changes_one_guarded_byte_only(self):
  out,proof=UI.fssa_patch(self.source,[dict(self.edit,line_pitch=29)],{})
  changed=[i for i,(a,b)in enumerate(zip(self.source,out))if a!=b]
  self.assertEqual(changed,[self.at+21]);self.assertEqual(out[self.at+21],29)
  self.assertEqual(proof['appended_pool_bytes'],0)
 def test_invalid_pitch_refused(self):
  for pitch in (0,15,65,255,True,29.0,'29'):
   with self.subTest(pitch=pitch),self.assertRaises(ValueError):UI.fssa_patch(self.source,[dict(self.edit,line_pitch=pitch)],{})
 def test_stale_binding_refused(self):
  with self.assertRaises(ValueError):UI.fssa_patch(self.source,[dict(self.edit,line_pitch=29,source_widget_sha256='0'*64)],{})
 def test_wrapping_preserves_complete_explanation(self):
  self.assertEqual(R.wrap(R.INTRO,950,22).split(),R.INTRO.split())
  self.assertEqual(R.wrap(R.PARTS,970,24).split(),R.PARTS.split())

if __name__=='__main__':unittest.main()
