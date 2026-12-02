"""Fit upgrade panels, support buttons and every shared turn countdown."""
import argparse, json, struct
from tools.common import ROOT, sha256, write_json
from tools import battle_layout as B, ui_catalog as U
from tools.review19_layout import width

VERSION='0.5.55'
DEST=ROOT/'work/translation/en/ui/review55_layout.json'
CHANGES={
 '569f1931c9d4012e7072':('[Z-Crystal: Upgrade]','Z-Crystal Upgrade'),
 '56b8cfdf3bd94bf24630':(': Full Upgrade Bonus',': Full Upg. Bonus'),
 'a55c9f4a6279c3d43bc0':('Terrain Rating [Air]\nTerrain Rating [Land]\nMovement','Air Rating\nLand Rating\nMove'),
 'fcd44b941a10c05d4d75':('Terrain Rating [Sea]\nTerrain Rating [Space]\n\nPower Part Slots\n','Sea Rating\nSpace Rating\n\nPart Slots\n'),
 '7128f98b9212c6df94dc':('Halves Barrier/Armor EN cost','Barrier/Armor EN'),
 '4a54bd9676782bcad57c':('Auto Team Setup','Auto Setup'),
 'f389867241edf6ea9376':('Automatic Naming','Auto Naming'),
 '816b03db648d0cabc6ef':('Name: Auto-Update','Update Names'),
 '489401ee03347cc0f034':('Search Settings','Search Options'),
}
SHOTS=(('crystal','fe90e654-bf6d-4467-b439-5295334b27e4'),
 ('upgrade','806aa8d6-64f7-4ec3-909d-17c1970fb7d8'),
 ('parts','9c56f10f-4190-45ad-962c-b94b479aed6b'),
 ('team','33c2afa5-d061-4fe7-98d2-008f79b67037'),
 ('countdown','a3515bde-57b0-473c-93ae-48d50edf0c66'))
PART_FULL="Nyan-Nyan's Famous Tuna Bun"
PART_DISPLAY='Nyan-Nyan Sp. Tuna Bun'
PART_QUAD=23

def plan():
 s=B.source();widgets={at:r for r in U.fssa_strings(s)for at in r['widget_offsets']};edits=[];bounds=[]
 def bind(at,en,x=None,limit=None):
  row=widgets[at];e=dict(widget_offset=at,en=en,source_sha256=sha256(row['raw']),
   source_widget_sha256=sha256(s[at:at+32]),notes='Keep native row pitch, colors, live values and selection state; fit this caption independently.')
  if x is not None:e['x']=(x-640)/640
  edits.append(e)
  if limit is not None:
   left=x if x is not None else 640+struct.unpack_from('>f',s,at+4)[0]*640
   for text in en.split('\n'):
    if not text:continue
    span=width(text,s[at+19]);gap=limit-left-span
    if gap<8:raise ValueError('Caption crosses its measured boundary: '+text)
    bounds.append(dict(widget_offset=at,text=text,left=left,width=span,limit=limit,gap=gap,quad=s[at+19]))
 # These are entire labels, not independent bracket fragments.
 bind(0x94ea4,'Z-Crystal Upgrade',limit=365)
 bind(0x99884,CHANGES['56b8cfdf3bd94bf24630'][1],limit=795)
 bind(0x9a044,CHANGES['a55c9f4a6279c3d43bc0'][1],limit=495)
 bind(0x9a064,CHANGES['fcd44b941a10c05d4d75'][1],limit=973)
 bind(0x9a084,CHANGES['7128f98b9212c6df94dc'][1],limit=500)
 # All eight buttons share a 224-pixel content area and centered text.
 menu=('Auto Setup','Auto Naming','Update Names','Sort Teams','Pack Teams',None,'Lecture Plates','Search Options','Reset All')
 menu_bounds=[]
 for at,text in zip(range(0xa1964,0xa1a85,32),menu):
  if text is None:continue
  bind(at,text)
  span=width(text,s[at+19])
  if span>216:raise ValueError('Support caption exceeds button: '+text)
  menu_bounds.append(dict(widget_offset=at,text=text,width=span,available=224,margin_each=(224-span)/2))
 # Four live item names share this column. Keep its row pitch, icons and
 # full item meanings; a smaller existing glyph quad fits every item.
 at=0x932a4;row=widgets[at]
 edits.append(dict(widget_offset=at,font_quad=PART_QUAD,source_sha256=sha256(row['raw']),
  source_widget_sha256=sha256(s[at:at+32]),notes='Keep native icon coordinates and line pitch. Scale this name column uniformly; preserve full item wording, except the documented specialty abbreviation.'))
 # Four copies: both map/status families and AM/NT-D variants. The colon
 # was independently drawn; blank it and give the number its own interval.
 pairs=[]
 for a,z in ((0x8f144,0x8f184),(0x8f1e4,0x8f224),(0xa4e24,0xa4e64),(0xa4ee4,0xa4f24)):
  if widgets[a]['text']!='あと' or widgets[z]['text']!='ターン':raise ValueError('Countdown source changed')
  bind(a,'Left:',x=550,limit=627.5)
  bind(a+32,'')
  bind(z,'turns',x=697,limit=790)
  pairs.append(dict(prefix=a,suffix=z,number_left=627.5,conservative_two_digit_right=683.5,suffix_left=697,number_gap=13.5))
 if {at for at,r in widgets.items()if r['text']=='あと'}!={a for a,z in ((0x8f144,0x8f184),(0x8f1e4,0x8f224),(0xa4e24,0xa4e64),(0xa4ee4,0xa4f24))}:
  raise ValueError('Shared countdown inventory changed')
 return dict(schema=1,version=VERSION,source_member_sha256=sha256(s),edits=edits,bounds=bounds,
  support_buttons=menu_bounds,countdowns=pairs,part_column=dict(quad=PART_QUAD,available=283,
   full_name=PART_FULL,display_name=PART_DISPLAY,meaning_review=dict(examined=79,in_scope=79,
   decision='Sp. abbreviates specialty; retain brand, tuna and bun. Other names keep their wording.')),
  live_values_changed=False,fonts_changed=False,runtime_verified=False)

def changes():
 path=ROOT/'work/translation/en/ui/expanded/menus.json';raw=path.read_text('utf8');data=json.loads(raw);audit=[]
 for rid,(old,new)in CHANGES.items():
  row=data['strings'][rid]
  if row['en']not in(old,new):raise ValueError('UI source changed: '+rid)
  if row['en']!=new:
   before=json.dumps(old,ensure_ascii=False);after=json.dumps(new,ensure_ascii=False)
   if raw.count(before)!=1:raise ValueError('Ambiguous JSON replacement: '+rid)
   raw=raw.replace(before,after);audit.append(dict(id=rid,old=old,new=new))
 out=[(path,raw)]
 for name in ('rpw_names.json','rpw_new/r_part_00.json','upgrade_messages.json'):
  p=ROOT/'work/translation/en/ui'/name;t=p.read_text('utf8')
  if PART_FULL in t:
   n=t.replace(PART_FULL,PART_DISPLAY);out.append((p,n))
   audit.append(dict(file=name,old=PART_FULL,new=PART_DISPLAY,meaning='Sp. abbreviates specialty; full source translation remains in review metadata.'))
 return out,audit

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 p=plan();files,audit=changes()
 for e in p['edits']:print(hex(e['widget_offset']),repr(e.get('en','<live names retained>')),e.get('x'))
 print('Text edits:',audit);print('Button margins:',p['support_buttons']);print('Minimum label gap:',min(r['gap']for r in p['bounds']))
 if not a.apply:print('DRY RUN: no data changed.');return
 for path,raw in files:
  old=path.read_bytes();out=raw.encode('utf8')
  if b'\r\n'in old and old.count(b'\n')==old.count(b'\r\n'):out=out.replace(b'\n',b'\r\n')
  path.write_bytes(out)
 write_json(DEST,p)
if __name__=='__main__':main()
