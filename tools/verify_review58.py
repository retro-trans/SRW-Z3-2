"""Independent compiled-field readback and portrait-safe font evidence."""
import argparse,json,struct,shutil
from tools.common import ROOT,sha256_file,write_json
from tools import review58_build as B,review58_text as T,ui_build as F,ui_hook as H,ui_layout_text as UI,library_build as L,dialogue as D,srvc as S
from tools.verify_review55 import widgets
from tools.source_text import library_fields
from tools.pipeline import config
from tools.cpk import CPK

def preview(b):
 from PIL import Image,ImageDraw,ImageFont
 font=F.atlas((B.BASE/'font_1.bin').read_bytes());page=Image.new('RGB',(1280,700),'#14201c');d=ImageDraw.Draw(page);label=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
 d.text((20,15),'0.5.58 actual-font constructed preview; live RPCS3 confirmation pending',font=label,fill='white')
 def draw(text,x,y,q=28,color='white'):
  for c in text:
   code=b['mapping'].get(c)or c.encode('cp932').hex();cx,cy=F.cell_xy(code);mask=Image.fromarray((font[cy:cy+32,cx:cx+32]&255).astype('uint8')).resize((q,q),Image.Resampling.LANCZOS)
   page.paste(Image.new('RGB',(q,q),color),(round(x),round(y)),mask);x+=b['widths'].get(c,32)*q/32
 d.text((20,65),'Scene heading: text stays clear of the portrait and both screen edges',font=label,fill='white')
 d.rectangle((20,110,1250,275),outline='#999999');d.rectangle((45,130,268,250),fill='#080808',outline='#888888')
 lines=('～Merida Island','Mithril Western Pacific Fleet HQ / Office～')
 for y,line in zip((150,198),lines):
  span=sum(b['widths'].get(c,32)for c in line)*28/32;draw(line,640-span/2,y)
 d.text((20,315),'Special abilities: full requested names, ordinary glyphs at the native 25px size',font=label,fill='white')
 d.rectangle((905,360,1267,475),fill='#7b8787',outline='#bbbbbb');draw('Absolute Defense System',946.5,380,25,'black');draw('Psycho-Frame',946.5,425,25,'black')
 d.text((20,520),'Unqualified speaker / pilot display',font=label,fill='white');draw('Rei Ayanami',50,560,28)
 d.text((500,520),'Explicitly qualified full name retains its qualifier',font=label,fill='white');draw('Rei Ayanami (Tentative Name)',500,560,25)
 path=ROOT/'work/ui/0.5.58/names-heading-native-preview.png';path.parent.mkdir(parents=True,exist_ok=True);page.save(path)
 return dict(path=str(path.relative_to(ROOT)),sha256=sha256_file(path),not_live_gameplay=True)

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));r=json.loads(B.PROOF.read_text('utf8'));parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Output changed: '+name)
 for name in set(b['outputs'])-B.CHANGED:
  if b['outputs'][name]!=parent['outputs'][name]:raise ValueError('Unrelated output changed')
 if b['mapping']!=parent['mapping']or b['widths']!=parent['widths']:raise ValueError('Font/advance changes')
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();read=H._reader(elf,H._headers(elf)[2]);hook=b['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes']);cases=[]
 for file in('review58_verified_0.5.58.json','review57_verified_0.5.57.json','review56_verified_0.5.56.json'):
  cases+=json.loads((ROOT/'work/ui'/file).read_text('utf8'))['hook']['cases']
 for c in cases:
  en=bytes.fromhex(c['encoded_hex']);ptr,_=runner.run(bytes.fromhex(c['key_hex'])+b'\0')
  if ptr is None or read(ptr,len(en)+1)!=en+b'\0':raise ValueError('Native lookup regression')
 with CPK(B.OUTPUT/'STGZ3OF2.cpk')as arc:
  for mid in {int(row['id'].split(':')[0])for row in r['stage']['changed_records']}:
   raw=arc.read(next(e for e in arc.files if e['id']==mid));blocks={}
   for ev in D.EVENT.finditer(raw.decode('latin1')):
    for n,m in enumerate(D.BLOCK.finditer(ev.group(2))):blocks[f'{mid}:{ev.group(1)}:{n}']=m.group(1).encode('latin1')
   for row in r['stage']['changed_records']:
    if row['id'].startswith(str(mid)+':')and blocks[row['id']]!=bytes.fromhex(row['encoded_hex']):raise ValueError('Compiled stage readback differs')
 for name in {row['archive']for row in r['library']['records']}:
  with CPK(B.OUTPUT/name)as arc:
   for row in r['library']['records']:
    if row['archive']!=name:continue
    raw=arc.read(next(e for e in arc.files if e['id']==row['id']));decoded=bytes(x if x in(0,0x5e)else x^0x5e for x in raw);_,fields=library_fields(raw);actual={f['tag']:decoded[f['offset']:f['offset']+f['bytes']]for f in fields}
    for tag,expected in row['fields'].items():
     if actual[tag]!=bytes.fromhex(expected['encoded_hex']):raise ValueError('Compiled Library readback differs')
 with CPK(B.OUTPUT/'RPW_DATA.CPK')as arc:rpw=arc.read(arc.files[0])
 if rpw!=(B.OUTPUT/'rpw.bin').read_bytes():raise ValueError('RPW archive/loose copy differs')
 js,pool=B.RP.pool_of(rpw);growth=r['rpw']['appended_pool_bytes']
 for row in r['rpw']['cells']:
  pos=row['pointer_offset']+(growth if row['pointer_offset']>=B.RP.pool_of((B.BASE/'rpw.bin').read_bytes())[0]['body_end']else 0);ptr=struct.unpack_from('<I',rpw,pos)[0]
  if pool[ptr:pool.index(b'\0',ptr)]!=bytes.fromhex(row['encoded_hex']):raise ValueError('Unqualified Rei display not compiled')
 data=(B.OUTPUT/'SRVC.BIN').read_bytes();blocks=S.parse(data,S.read_table(elf,len(data)))
 for row in r['voice']['strings']:
  block=blocks[row['block']]
  for k in row['line_references']:
   if S.string_at(data,block.pool+block.offs[k])!=bytes.fromhex(row['encoded_hex']):raise ValueError('Battle quote name readback differs')
 # No AID change is needed: compare the preserved archive to all fresh widgets.
 with CPK(B.OUTPUT/'AIDDATAPACK.CPK')as arc:aid=arc.read(next(e for e in arc.files if e['id']==0))
 fresh=UI.plan(config(ROOT/'config/tengoku.json'),b['mapping'])['members'][0];actual,expected=widgets(aid,b['mapping']),widgets(fresh,b['mapping'])
 if set(actual)!=set(expected):raise ValueError('Widget inventory changed')
 for at,(row,state)in actual.items():
  want,other=expected[at]
  if row['raw']!=want['raw']or state[4:]!=other[4:]:raise ValueError('Inherited widget differs: '+hex(at))
 from tools.review56_text import gold_cases
 from tools.review57_layout import native_counters
 r.update(fresh_source_widget_comparisons=len(actual),native_lookup_cases=len(cases),gold_cases=gold_cases(elf,b['mapping']),inherited_counter_cases=native_counters(elf),
  packaged_stage_records_verified=len(r['stage']['changed_records']),packaged_library_records_verified=len(r['library']['records']),
  packaged_voice_strings_verified=len(r['voice']['strings']),full_font_archive_unchanged=True,runtime_verified=False)
 return b,r

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--preview',action='store_true');ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 if a.preview:print(preview(json.loads((B.BASE/'build.json').read_text('utf8'))));return
 b,r=verify();print('Verified',r['fresh_source_widget_comparisons'],'widgets;',r['native_lookup_cases'],'native lookups;',r['packaged_stage_records_verified'],'stage,',r['packaged_library_records_verified'],'Library records;',r['packaged_voice_strings_verified'],'battle quotes.')
 if not a.apply:print('DRY RUN: no evidence written.');return
 r['preview']=preview(b);r['screenshots']=[]
 for n,ident in enumerate(('2fce899d-5f80-4d00-a26b-16ff1270ea13','99fefd4a-7b8c-4284-aa8c-754b4bd877d1','0377f3c3-1811-493c-b5ed-5408dd26a0b4','35f348c2-fd62-4db1-be4e-8928dd957aab'),1):
  src=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp')/f'codex-clipboard-{ident}.png';dest=ROOT/f'incoming/2026-12-02-names-heading/{n}.png';dest.parent.mkdir(parents=True,exist_ok=True)
  if dest.exists():
   if sha256_file(src)!=sha256_file(dest):raise ValueError('Screenshot collision')
  else:shutil.copyfile(src,dest)
  r['screenshots'].append(dict(path=str(dest.relative_to(ROOT)),sha256=sha256_file(dest),platform='RPCS3',exact_version_unconfirmed=True))
 write_json(B.PROOF,r)
if __name__=='__main__':main()
