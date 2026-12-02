"""Independent packaged readback and constructed native-font layout evidence."""
import argparse,json,struct,shutil
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review56_build as B,review56_text as T,ui_layout_text as UI,ui_hook as H,library_build as L,dialogue_build as DB,dialogue as D
from tools import ui_build as F
from tools.verify_review55 import widgets
from tools.cpk import CPK
from tools.pipeline import config

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));report=json.loads(B.PROOF.read_text('utf8'));parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if report['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Build metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Packaged output changed: '+name)
 for name in set(b['outputs'])-B.CHANGED:
  if b['outputs'][name]!=parent['outputs'][name]:raise ValueError('Unrelated output changed')
 if b['mapping']!=parent['mapping']or b['widths']!=parent['widths']:raise ValueError('Font metrics changed')
 with CPK(B.OUTPUT/'AIDDATAPACK.CPK')as arc:aid=arc.read(next(e for e in arc.files if e['id']==0))
 actual=widgets(aid,b['mapping']);fresh=UI.plan(config(ROOT/'config/tengoku.json'),b['mapping'])['members'][0];expected=widgets(fresh,b['mapping'])
 if set(actual)!=set(expected):raise ValueError('Widget inventory changed')
 for at,(row,state)in actual.items():
  want,other=expected[at]
  if row['raw']!=want['raw']or state[4:]!=other[4:]:raise ValueError('Fresh widget differs at '+hex(at))
 for at in (0x8f144,0x8f1e4,0xa4e24,0xa4ee4):
  if actual[at][0]['text']!='Left:':raise ValueError('Inherited NT-D/AM counter fix missing')
 for at in (0x8f184,0x8f224,0xa4e64,0xa4f24,0x8f364):
  if actual[at][1][19]!=20 or abs(640+struct.unpack_from('>f',actual[at][1],4)[0]*640-691.5)>.001:raise ValueError('Countdown suffix exceeds narrow panel')
 if actual[0x8f344][0]['text']!='In:':raise ValueError('Solar counter fix missing')
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();rd=H._reader(elf,H._headers(elf)[2]);hook=b['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes'])
 for c in report['hook']['cases']:
  p,_=runner.run(bytes.fromhex(c['key_hex'])+b'\0');en=bytes.fromhex(c['encoded_hex'])
  if p is None or rd(p,len(en)+1)!=en+b'\0':raise ValueError('Packaged native lookup failed')
 gold=T.gold_cases(elf,b['mapping'])
 with CPK(B.OUTPUT/'STGZ3OF2.cpk')as arc:
  for mid in sorted({int(r['id'].split(':')[0])for r in report['dialogue']['changed_records']}):
   raw=arc.read(next(e for e in arc.files if e['id']==mid));text=raw.decode('latin1');blocks={}
   for ev in D.EVENT.finditer(text):
    for n,m in enumerate(D.BLOCK.finditer(ev.group(2))):blocks[f'{mid}:{ev.group(1)}:{n}']=m.group(1).encode('latin1')
   for r in report['dialogue']['changed_records']:
    if not r['id'].startswith(str(mid)+':'):continue
    want=DB.encode(r['after'],B.DL.mapping_for(r['id'],b['mapping']))
    if blocks[r['id']]!=want:raise ValueError('Packaged dialogue differs')
    for line in r['after'].split('\n'):
     if line.count('《')!=line.count('》'):raise ValueError('Packaged link split')
 bounds=T.layout()['bounds']
 if bounds['number_left']-bounds['prefix_right']<8 or bounds['suffix_left']-bounds['number_right_conservative']<8 or bounds['suffix_right']>bounds['panel_right']-8:raise ValueError('Countdown interval collision')
 if bounds['funds_left']-bounds['faction_right']<8:raise ValueError('Faction header collision')
 report.update(fresh_source_widget_comparisons=len(actual),native_lookup_cases=len(report['hook']['cases']),gold_cases=gold,
  all_four_inherited_countdowns_rechecked=True,full_font_archive_unchanged=b['outputs']['TPACKPS3.CPK']==parent['outputs']['TPACKPS3.CPK'],
  packaged_dialogue_records_verified=len(report['dialogue']['changed_records']),runtime_verified=False)
 return b,report

def preview(b):
 from PIL import Image,ImageDraw,ImageFont
 font=F.atlas((B.OUTPUT/'font_1.bin').read_bytes());page=Image.new('RGB',(1280,1100),'#061c19');d=ImageDraw.Draw(page);label=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
 d.text((20,12),'0.5.56 — native-font constructed preview; live RPCS3 confirmation pending',font=label,fill='white')
 def draw(text,x,y,q=28,color='white'):
  start=x
  for c in text:
   if c=='\n':x=start;y+=36;continue
   if c in '《》':continue
   if c=='　':x+=q;continue
   if c not in b['mapping']:continue
   cx,cy=F.cell_xy(b['mapping'][c]);mask=Image.fromarray((font[cy:cy+32,cx:cx+32]&255).astype('uint8')).resize((q,q),Image.Resampling.LANCZOS)
   page.paste(Image.new('RGB',(q,q),color),(round(x),round(y)),mask);x+=b['widths'].get(c,32)*q/32
  return x
 d.text((24,55),'NT-D / AM — inherited fix, all four copies',font=label,fill='white')
 for y,num in ((95,'5'),(145,'99')):
  d.rectangle((525,y-4,751.5,y+34),outline='#ff8ade');draw('Left:',550,y,25,'#ff976e');draw(num,627.5,y,28,'#ffff00');draw('turns',691.5,y,20,'#ff976e')
 d.text((24,205),'Microwave arrival — digit and unavailable states',font=label,fill='white')
 for y,num in ((245,'3'),(295,'-')):
  d.rectangle((525,y-6,751.5,y+34),outline='#bcb8ff');draw('In:',550,y,23,'#f29cf7');draw(num,627.5,y,28,'white');draw('turns',691.5,y,20,'#f29cf7')
 d.text((24,355),'Get Result header / Gold formatter',font=label,fill='white')
 d.rectangle((100,391,1200,440),fill='#7a8d8b');draw('A',124,400,28,'black');draw(T.FACTION_DISPLAY,155.5,400,32,'black');draw('Funds',495.5,400,28,'#fff478');draw('15000',650,400,28,'white');draw('Z-Chips',770,400,28,'#fff478');draw('10',940,400,28,'white')
 draw('Gold 30000',495,465,28,'white')
 d.text((24,525),'Insaraum\'s Treasure — complete two-line native footer',font=label,fill='white')
 draw('Grants the Love Spirit effect.\nUsable once per map.',245,560,23,'#b29dff')
 d.text((24,660),'Linked term / Rand correction — native font; player name shown as a sample',font=label,fill='white')
 draw('Thank you for your cooperation during the\nTime Prison War.',90,700,28)
 draw("Let's do this, LAMDO. If you're gonna save me, I'll save\nyou, too.",90,810,28)
 d.text((24,920),'Longest consumable alias — regular glyphs, conservative 540px panel',font=label,fill='white')
 d.rectangle((245,965,785,1005),outline='#bcb8ff');draw('Allied team: all regain 5000 HP/50 EN.',245,970,28,'#b29dff')
 folder=ROOT/'work/ui'/T.VERSION;folder.mkdir(parents=True,exist_ok=True);path=folder/'six-issues-native-preview.png';page.save(path)
 return dict(path=str(path.relative_to(ROOT)),sha256=sha256_file(path),not_live_gameplay=True)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();b,r=verify()
 print('Verified',r['fresh_source_widget_comparisons'],'fresh widgets;',r['native_lookup_cases'],'native lookups;',len(r['gold_cases']),'gold amounts;',r['packaged_dialogue_records_verified'],'compiled dialogue blocks.')
 if not a.apply:print('DRY RUN: no evidence written.');return
 r['preview']=preview(b);r['screenshots']=[]
 for n,ident in enumerate(('98dce541-2ee9-4b74-ae3b-5738cea59cbe','6b1f03e6-58b0-4d62-b102-4dc39e7ede3b','61a877e1-1bfb-49b5-89dc-2027ab0385a0','d1b6be53-0240-4150-9ae4-e5ccc3b6226e','a500d489-748c-4921-a9aa-2c8f05b2a216','e51844bb-fce5-4e75-8875-05984728cab3'),1):
  src=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp')/f'codex-clipboard-{ident}.png';dest=ROOT/f'incoming/2026-12-02-six-issues/{n}.png';dest.parent.mkdir(parents=True,exist_ok=True)
  if dest.exists():
   if sha256_file(dest)!=sha256_file(src):raise ValueError('Screenshot collision')
  else:shutil.copyfile(src,dest)
  r['screenshots'].append(dict(issue=n,path=str(dest.relative_to(ROOT)),sha256=sha256_file(dest),platform='RPCS3',exact_version_unconfirmed=True))
 write_json(B.PROOF,r)
if __name__=='__main__':main()
