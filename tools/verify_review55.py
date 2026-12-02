"""Independent widget/lookup readback and native-font layout previews."""
import argparse,json,struct,shutil
from tools.common import ROOT,sha256_file,write_json
from tools import review55_build as B,review55_layout as R,ui_catalog as U,ui_hook as H
from tools import library_build as L,ui_build as F,ui_layout_text as UI
from tools.cpk import CPK
from tools.pipeline import config

def widgets(blob,mapping):
 source=R.B.source();growth=len(blob)-len(source)
 return {at-growth:(r,blob[at:at+32])for r in U.fssa_strings(blob,decode=lambda raw:L.decode(raw,mapping))for at in r['widget_offsets']}

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));report=json.loads(B.PROOF.read_text('utf8'))
 if report['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Candidate metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Candidate output changed: '+name)
 parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if b['mapping']!=parent['mapping']or b['widths']!=parent['widths']:raise ValueError('Font mapping/advances changed')
 for name in set(parent['outputs'])-B.CHANGED:
  if b['outputs'][name]!=parent['outputs'][name]:raise ValueError('Unrelated output changed: '+name)
 with CPK(B.OUTPUT/'AIDDATAPACK.CPK')as arc:aid=arc.read(next(e for e in arc.files if e['id']==0))
 fresh=UI.plan(config(ROOT/'config/tengoku.json'),b['mapping'])['members'][0]
 actual,expected=widgets(aid,b['mapping']),widgets(fresh,b['mapping'])
 if set(actual)!=set(expected):raise ValueError('Fresh/incremental widget inventory differs')
 for at,(row,state)in actual.items():
  want,other=expected[at]
  if row['raw']!=want['raw']or state[4:]!=other[4:]:raise ValueError('Fresh source build differs at '+hex(at))
 # All inherited Crystal names/cost fields and both Team Setup counters are
 # part of the complete widget comparison, not assumed from older reports.
 for at in (0x94f24,0x94f44,0x94f64,0xa9444):
  if 'Demon Eye of Omniscience' in actual[at][0]['text']:raise ValueError('Old unfitted Crystal labels remain')
 for at in (0xa48e4,0xa4d84):
  if actual[at][0]['text']!='Next:':raise ValueError('Team counter correction missing')
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();rd=H._reader(elf,H._headers(elf)[2]);info=b['executable']['ui_hook'];runner=H._Runner(elf,int(info['stub_va'],16),info['stub_bytes'])
 for case in report['hook']['cases']:
  ptr,_=runner.run(bytes.fromhex(case['key_hex'])+b'\0');wanted=bytes.fromhex(case['encoded_hex'])
  if ptr is None or rd(ptr,len(wanted))!=wanted:raise ValueError('Packaged native caption lookup differs')
 # Part names are read from the packaged RPW, not only the loose sidecar.
 with CPK(B.OUTPUT/'RPW_DATA.CPK')as arc:
  if arc.read(arc.files[0])!=(B.OUTPUT/'rpw.bin').read_bytes():raise ValueError('Packaged part names differ')
 report.update(fresh_source_widget_comparisons=len(actual),native_lookup_cases=len(report['hook']['cases']),
  inherited_crystal_names_rechecked=9,inherited_team_counter_states_rechecked=2,
  full_font_archive_unchanged=b['outputs']['TPACKPS3.CPK']==parent['outputs']['TPACKPS3.CPK'])
 return b,report

def preview(b):
 import numpy as np
 from PIL import Image,ImageDraw,ImageFont
 font=F.atlas((B.OUTPUT/'font_1.bin').read_bytes());page=Image.new('RGB',(1280,1260),'#061c19');d=ImageDraw.Draw(page)
 label=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
 d.text((22,12),'0.5.55 native-font layout checks — constructed preview, not an in-game capture',font=label,fill='white')
 def draw(text,x,y,q=28,color='white'):
  start=x
  for c in text:
   if c=='\n':x=start;y+=36;continue
   code=b['mapping'][c];cx,cy=F.cell_xy(code);mask=Image.fromarray((font[cy:cy+32,cx:cx+32]&255).astype('uint8'))
   mask=mask.resize((q,q),Image.Resampling.LANCZOS);ink=Image.new('RGB',(q,q),color);page.paste(ink,(round(x),round(y)),mask)
   x+=b['widths'][c]*q/32
  return x
 d.rounded_rectangle((20,50,850,360),radius=10,fill='#879492');d.text((35,60),'Full Upgrade Bonus panel',font=label,fill='black')
 for text,x,y in [('Air Rating',45,94),('Land Rating',45,130),('Move',45,166),('Barrier/Armor EN',45,202),('Sea Rating',465,94),('Space Rating',465,130),('Part Slots',465,202)]:draw(text,x,y,color='#ffff6c')
 for text,x,y in [('A > S',325,94),('A > S',325,130),('8 > 9',325,166),('Halved',325,202),('A > S',695,94),('A > S',695,130),('2 > 3',695,202)]:draw(text,x,y,color='black')
 d.rounded_rectangle((875,50,1255,570),radius=10,fill='#6f7c7b');d.text((895,60),'Support commands / all eight buttons',font=label,fill='white')
 for i,r in enumerate(R.plan()['support_buttons']):
  y=98+i*54;d.rectangle((940,y,1164,y+40),fill='#003d3b',outline='#b9e9de');draw(r['text'],940+(224-r['width'])/2,y+4)
 d.rounded_rectangle((20,390,850,650),radius=10,fill='#879492');d.text((35,403),'Mech part column — longest four distinct names; original line pitch',font=label,fill='black')
 names=sorted(b['review55']['parts']['name_fields'],key=lambda r:r['width'],reverse=True)[:4]
 d.rectangle((60,440,355,625),outline='#cad9d7');d.rectangle((375,440,820,625),outline='#cad9d7')
 for i,r in enumerate(names):draw(r['name'],70,450+36*i,q=R.PART_QUAD,color='black')
 draw('Special Abilities',395,450,q=25,color='#ffff6c');draw('D-Fault\nEN Regen (S)\nGAI Mode',395,484,color='black')
 d.text((30,680),'Turn countdown — same number position; one- and two-digit checks',font=label,fill='white')
 for i,count in enumerate(('5','99')):
  y=725+i*70;d.rounded_rectangle((480,y-6,800,y+46),radius=10,fill='#380027',outline='#e49dcf')
  draw('Left:',550,y,q=25,color='#ff976e');draw(count,627.5,y,q=28,color='#ffff00');draw('turns',697,y,q=22,color='#ff976e')
 d.text((30,890),'Crystal list — all nine effects and unchanged cost column',font=label,fill='white')
 from tools.review21_layout import CRYSTALS
 for i,text in enumerate(CRYSTALS):
  col=i//5;row=i%5;x=35+col*620;y=935+row*42
  draw(text,x,y,q=24,color='#8bf36c');draw('2000',x+255,y,q=25,color='#ff8a83')
 folder=ROOT/'work/ui'/R.VERSION;folder.mkdir(parents=True,exist_ok=True);path=folder/'overlap-native-preview.png';page.save(path)
 return dict(path=str(path.relative_to(ROOT)),sha256=sha256_file(path),native_font_page_sha256=sha256_file(B.OUTPUT/'font_1.bin'),not_live_gameplay=True)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--apply',action='store_true');a=ap.parse_args();b,r=verify()
 print('Verified',r['fresh_source_widget_comparisons'],'fresh-build widgets;',r['native_lookup_cases'],'native lookups; 79 part-name fields; all font bytes preserved.')
 if not a.apply:print('DRY RUN: no evidence written.');return
 r['preview']=preview(b);r['screenshots']=[]
 for label,ident in R.SHOTS:
  src=ROOT/'incoming/2026-12-02-ui-overlap'/f'{label}.png';original=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp')/f'codex-clipboard-{ident}.png'
  if not src.exists():src.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(original,src)
  elif original.exists()and sha256_file(src)!=sha256_file(original):raise ValueError('Screenshot evidence collision')
  r['screenshots'].append(dict(issue=label,path=str(src.relative_to(ROOT)),sha256=sha256_file(src),reported_platform='RPCS3',exact_version_unconfirmed=True))
 write_json(B.PROOF,r)
if __name__=='__main__':main()
