"""Independent packed/fresh UI readback and actual-font panel projections."""
import argparse,json,struct,shutil
from tools.common import ROOT,sha256_file,write_json
from tools import review61_build as B,review61_layout as T,ui_layout_text as UI,ui_hook as H,ui_build as F
from tools import menu_layout as M,review60_check as C
from tools.verify_review55 import widgets
from tools.cpk import CPK
from tools.pipeline import config

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));r=json.loads(B.PROOF.read_text('utf8'));parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Candidate metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Candidate output changed: '+name)
 for name in set(parent['outputs'])-B.CHANGED:
  if b['outputs'][name]!=parent['outputs'][name]:raise ValueError('Unrelated output changed: '+name)
 if b['mapping']!=parent['mapping']or b['widths']!=parent['widths']:raise ValueError('Font shapes/advances changed')
 with CPK(B.OUTPUT/'AIDDATAPACK.CPK')as arc:aid=arc.read(next(e for e in arc.files if e['id']==0))
 fresh=UI.plan(config(ROOT/'config/tengoku.json'),b['mapping'])['members'][0]
 actual,expected=widgets(aid,b['mapping']),widgets(fresh,b['mapping'])
 if set(actual)!=set(expected):raise ValueError('Fresh widget inventory differs')
 for at,(row,state)in actual.items():
  want,other=expected[at]
  if row['raw']!=want['raw']or state[4:]!=other[4:]:raise ValueError('Fresh widget differs: '+hex(at))
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();rd=H._reader(elf,H._headers(elf)[2]);hook=b['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes'])
 for row in T.hook_entries(H.PREPARED.read_bytes(),b['mapping']):
  ptr,_=runner.run(row['key']+b'\0')
  if ptr is None or rd(ptr,len(row['english'])+1)!=row['english']+b'\0':raise ValueError('Native separator lookup failed')
 count=0
 for filename in('review58_verified_0.5.58.json','review57_verified_0.5.57.json','review56_verified_0.5.56.json'):
  for c in json.loads((ROOT/'work/ui'/filename).read_text('utf8'))['hook']['cases']:
   en=bytes.fromhex(c['encoded_hex']);ptr,_=runner.run(bytes.fromhex(c['key_hex'])+b'\0')
   if ptr is None or rd(ptr,len(en)+1)!=en+b'\0':raise ValueError('Inherited lookup failed')
   count+=1
 # Numeric elements are not edited, including the selected/maximum quantities.
 source=T.B.source();grow=len(aid)-len(source);start,end=struct.unpack_from('>II',source,0x50)
 with CPK(B.BASE/'AIDDATAPACK.CPK')as arc:old=arc.read(next(e for e in arc.files if e['id']==0))
 oldgrow=len(old)-len(source)
 if aid[start+grow:end+grow]!=old[start+oldgrow:end+oldgrow]:raise ValueError('Live UI elements changed')
 heading=C.headings(elf,b)
 r.update(fresh_source_widget_comparisons=len(actual),native_separator_lookup_cases=2,inherited_lookup_cases=count,
  inherited_heading_cases=heading['native_encoding_cases'],numeric_elements_preserved=(end-start)//12,
  full_font_archive_unchanged=True,stage_and_voices_unchanged=True,runtime_verified=False)
 return b,r

def preview(b):
 from PIL import Image,ImageDraw,ImageFont
 import numpy as np
 atlas=F.atlas((B.OUTPUT/'font_1.bin').read_bytes());inverse={v:k for k,v in b['mapping'].items()}
 plan=T.plan();source=T.B.source();by={r['widget_offset']:r for r in plan['edits']};files=[];folder=ROOT/'work/ui'/T.VERSION;folder.mkdir(parents=True,exist_ok=True)
 for kind in ('replay','carry','name','sound'):
  page=Image.new('RGB',(1280,720),'#092b25');d=ImageDraw.Draw(page);label=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
  d.text((16,8),'0.5.61 '+kind+' — actual-font projection; live RPCS3 confirmation pending',font=label,fill='white')
  def draw(text,x,y,q=28,color='white',pitch=32,blank=False):
   encoded=M.encode(dict(en=text,**({'blank_bullet':True}if blank else {})),b['mapping']);left=x
   for token in H.tokens(encoded):
    if token==b'\n':x=left;y+=pitch;continue
    code=token.hex();cx,cy=F.cell_xy(code);tile=atlas[cy:cy+32,cx:cx+32]
    for mask,ink in ((tile>>8,'#000000'),(tile&255,color)):
     m=Image.fromarray(mask.astype('uint8')).resize((q,q),Image.Resampling.LANCZOS);page.paste(Image.new('RGB',(q,q),ink),(round(x),round(y)),m)
    x+=b['widths'].get(inverse.get(code,''),32)*q/32
   return x
  def edit(at,x,y,color='white'):
   e=by[at];draw(e['en'],x,y,e.get('font_quad',source[at+19]),color,e.get('line_pitch',source[at+21]),e.get('blank_bullet',False))
  if kind=='replay':
   d.rectangle((80,98,1205,585),fill='#929e9d',outline='#b9c87d');d.rectangle((95,249,1190,570),fill='#252002',outline='#d1ca14')
   edit(0x9a2a4,113.5,122,'black');edit(0x9a2c4,113.5+T.width(T.UPGRADE,22),180,'#65ffff')
   draw('Funds, Z-Chips and PP carry over as follows.',330,281)
   edit(0x9a304,386,329);draw(' 50%\n 75%\n100%',632,327,color='#75ed6d');edit(0x9a344,155,471)
  elif kind=='carry':
   edit(0x95c64,16.5,40,'#60e7ec');edit(0x95d04,405.5,42,'#e5df55');draw('0\n50',582,42,pitch=32)
   edit(0x95cc4,415.5,164,'#e5df55');edit(0x95ce4,535,164,'#e5df55')
   names=['Micro ZONE',"Ikue's Snack",'Wakame Bread','Andromeda-yaki','Nyan-Nyan Sp. Tuna Bun','DMJ Collection',"Insaraum's Treasure",'Adrenaline Ampule','Psychic Reactor',"Kamina's Shades"]
   for i,name in enumerate(names):
    y=202+32*i;draw(name,103.5,y,25);draw('(50)'if i==6 else '( 2)',424,y);draw('0',564,y)
   edit(0x95d44,708.5,557,'#e5df55');draw('All',824,557,25,color='#58c7ca');draw('Mech  Terr.  Cost  Spec.',899,557,25,color='#58c7ca')
  elif kind=='name':
   d.rectangle((310,120,1175,270),outline='#89dfdd');edit(0x91804,345,164,'#ece962');draw('Hibiki',475,164);draw('Kamishiro',763,164);draw('Hibiki',475,204)
   draw('Name and nickname input positions are preserved.',320,330,25)
  else:
   edit(0x94604,191.5,177);edit(0x94664,191.5,297)
   # Runtime option templates use their menu-specific centers.
   for txt,x in [('Special Theme',615),('Squad',785),('Mech Theme',950)]:draw(txt,x,297,22,color='#e9b940')
   edit(0x94a64,191.5,377);edit(0x94a44,191.5,457);draw('Fixed                              Switch',660,337);draw('Squad                              Mech',660,377)
   draw('Game System',645,417);draw('User Theme',950,417,25)
  path=folder/(kind+'-native-preview.png');page.save(path);files.append(dict(path=str(path.relative_to(ROOT)),sha256=sha256_file(path),not_live_gameplay=True))
 return files

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();b,r=verify()
 print('Fresh/packed widgets:',r['fresh_source_widget_comparisons'],'inherited lookups:',r['inherited_lookup_cases'],'heading cases:',r['inherited_heading_cases'])
 if not a.apply:print('DRY RUN: no evidence written.');return
 r['previews']=preview(b);r['screenshots']=[]
 for label,ident in T.SHOTS:
  src=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp')/('codex-clipboard-'+ident+'.png');dest=ROOT/f'incoming/2026-12-08-four-ui-fixes/{label}.png';dest.parent.mkdir(parents=True,exist_ok=True)
  if dest.exists() and sha256_file(dest)!=sha256_file(src):raise ValueError('Screenshot changed')
  if not dest.exists():shutil.copyfile(src,dest)
  r['screenshots'].append(dict(label=label,path=str(dest.relative_to(ROOT)),sha256=sha256_file(dest)))
 write_json(B.PROOF,r)
if __name__=='__main__':main()
