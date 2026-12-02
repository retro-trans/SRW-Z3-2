"""Packaged/fresh widget comparison, native lookup and font evidence."""
import argparse,json,struct,shutil
from tools.common import ROOT,sha256_file,write_json
from tools import review57_build as B,review57_layout as T,ui_build as F,ui_hook as H,ui_layout_text as UI,native_labels as N,status_layout as S
from tools.verify_review55 import widgets
from tools.cpk import CPK
from tools.pipeline import config

def preview(b):
 from PIL import Image,ImageDraw,ImageFont
 import numpy as np
 font=F.atlas((B.BASE/'font_1.bin').read_bytes());page=Image.new('RGB',(1100,850),'#061c19');d=ImageDraw.Draw(page);label=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
 def caption(text,y):d.text((24,y),text,font=label,fill='white')
 def draw(text,x,y,q=25,native=False,color='#ffffa0',pitch=None,row=32):
  start=x
  for c in text:
   if c=='\n':x=start;y+=row;continue
   key=N.PREFIX+c if native else c
   code=b['mapping'].get(key)or(c.encode('cp932').hex()if ord(c)>127 else None)
   if code is None:raise ValueError('Preview glyph absent: '+c)
   cx,cy=F.cell_xy(code);tile=font[cy:cy+32,cx:cx+32]
   for mask,ink in ((tile>>8,'#000000'),(tile&255,color)):
    m=Image.fromarray(mask.astype('uint8')).resize((q,q),Image.Resampling.LANCZOS);page.paste(Image.new('RGB',(q,q),ink),(round(x),round(y)),m)
   x+=pitch if pitch is not None else b['widths'].get(key,32)*q/32
  return x
 def number(value,endpoint,y,q,pitch):
  text=str(value).translate(str.maketrans('0123456789','０１２３４５６７８９'))
  draw(text,endpoint-.5-len(text)*pitch+pitch-q,y,q,pitch=pitch,color='white')
 caption('0.5.57 native-font constructed preview - live RPCS3 confirmation pending',14)
 caption('Sub Order - native capacities, including the full displayed digit ranges',58)
 for y,unused,cap,left in ((95,41,24,24),(180,999,99,99)):
  d.rectangle((24,y-5,383,y+72),fill='#493b21',outline='#b9ac73')
  draw('Undeployed:\nSlots:',59.5,y,25,True,row=32);draw('Left:',203.5,y+32,25,True)
  number(unused,305,y,25,15);number(cap,193.5,y+32,25,15);number(left,327,y+31,28,17)
 caption('Mini pilot cards - the same one-cell alphabet as CQB/RNG; original row pitch',290)
 for shift in (0,430):
  d.rectangle((24+shift,326,416+shift,407),fill='#041727',outline='#308090')
  for x,a,z in ((48,'CQB','RNG'),(146,'SKL','DEF'),(244,'EVD','HIT')):
   draw(S.CELL[a]+'\n'+S.CELL[z],x+shift,340,21,color='#59dfe9',row=24)
   draw('197\n147',x+29+shift,340,21,color='white',row=24)
 caption('Mini mech cards - compact labels and heading, 4-digit Armor retained',445)
 for shift in (0,430):
  d.rectangle((24+shift,485,416+shift,634),fill='#041727',outline='#308090')
  d.rectangle((245+shift,478,400+shift,552),outline='#308090')
  draw('Upgrades',266+shift,483,18,True);draw('0% RANK 0',266+shift,515,21,color='#59dfe9')
  draw('Arm.\nMob.\nHit',33+shift,553,17,True,row=24)
  draw('1400\n135\n150',89+shift,550,21,color='white',row=24)
 caption('Context command - full wording at 25px; movement caps and footer',674)
 d.rectangle((24,710,248,756),outline='#30b8b8');draw('Mech/Wpn Upg',37,718,25,color='white')
 d.rectangle((340,710,372,739),outline='#aaaaaa');draw('MV',341.5,713,16,True)
 draw('MV',480,713,18,True);draw('8 / Air Grd',520,713,21,color='white')
 folder=ROOT/'work/ui'/T.VERSION;folder.mkdir(parents=True,exist_ok=True);path=folder/'compact-panels-native-preview.png';page.save(path)
 return dict(path=str(path.relative_to(ROOT)),sha256=sha256_file(path),not_live_gameplay=True)

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));r=json.loads(B.PROOF.read_text('utf8'));parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Packaged output changed: '+name)
 for name in set(b['outputs'])-B.CHANGED:
  if b['outputs'][name]!=parent['outputs'][name]:raise ValueError('Unrelated output changed')
 if b['mapping']!=parent['mapping']or b['widths']!=parent['widths']:raise ValueError('Font mapping/advances changed')
 with CPK(B.OUTPUT/'AIDDATAPACK.CPK')as arc:aid=arc.read(next(e for e in arc.files if e['id']==0))
 actual=widgets(aid,b['mapping']);fresh=UI.plan(config(ROOT/'config/tengoku.json'),b['mapping'])['members'][0];expected=widgets(fresh,b['mapping'])
 if set(actual)!=set(expected):raise ValueError('Widget inventory changed')
 for at,(row,state)in actual.items():
  want,other=expected[at]
  if row['raw']!=want['raw']or state[4:]!=other[4:]:raise ValueError('Fresh widget differs: '+hex(at))
 growth=len(aid)-len(T.B.source());fresh_growth=len(fresh)-len(T.B.source())
 for e in T.plan()['element_edits']:
  at=e['element_offset']
  if aid[at+growth:at+growth+12]!=fresh[at+fresh_growth:at+fresh_growth+12]:raise ValueError('Numeric element differs')
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();rd=H._reader(elf,H._headers(elf)[2]);hook=b['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes'])
 for row in T.hook_entries(H.PREPARED.read_bytes(),b['mapping']):
  ptr,_=runner.run(row['key']+b'\0')
  if ptr is None or rd(ptr,len(row['english'])+1)!=row['english']+b'\0':raise ValueError('Packaged card lookup differs')
 # Retest inherited .56 lookup payloads and gold constructor after extending
 # its dictionary. Stage, voices and fonts are carried byte-for-byte.
 prior=json.loads(B.P.PROOF.read_text('utf8'))
 for case in prior['hook']['cases']:
  en=bytes.fromhex(case['encoded_hex']);ptr,_=runner.run(bytes.fromhex(case['key_hex'])+b'\0')
  if ptr is None or rd(ptr,len(en)+1)!=en+b'\0':raise ValueError('Inherited lookup regression')
 from tools.review56_text import gold_cases
 gold=gold_cases(elf,b['mapping'])
 r.update(fresh_source_widget_comparisons=len(actual),native_lookup_cases=4,inherited_lookup_cases=len(prior['hook']['cases']),
  native_counters=T.native_counters(elf),gold_cases=gold,full_font_archive_unchanged=True,stage_and_voices_unchanged=True,runtime_verified=False)
 return b,r

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--preview',action='store_true');ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 if a.preview:
  b=json.loads((B.BASE/'build.json').read_text('utf8'));print(preview(b));return
 b,r=verify();print('Verified',r['fresh_source_widget_comparisons'],'widgets;',r['native_lookup_cases']+r['inherited_lookup_cases'],'native lookups;',len(r['native_counters']),'numeric cases.')
 if a.apply:
  r['preview']=preview(b);r['screenshots']=[]
  for n,ident in enumerate(('43dca134-4a2e-4b26-9446-c26de183528f','fab648d2-2555-4f44-b687-75af773733c8','1dec480b-9e64-4799-a89d-4a1db18e8731'),1):
   src=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp')/f'codex-clipboard-{ident}.png';dest=ROOT/f'incoming/2026-12-02-compact-panels/{n}.png';dest.parent.mkdir(parents=True,exist_ok=True)
   if dest.exists():
    if sha256_file(dest)!=sha256_file(src):raise ValueError('Screenshot collision')
   else:shutil.copyfile(src,dest)
   r['screenshots'].append(dict(path=str(dest.relative_to(ROOT)),sha256=sha256_file(dest),platform='RPCS3',exact_version_unconfirmed=True))
  write_json(B.PROOF,r)
 else:print('DRY RUN: no evidence written.')
if __name__=='__main__':main()
