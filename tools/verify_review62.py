"""Read back all emblem states and render the complete five-emblem footer set."""
import argparse,json,shutil
from tools.common import ROOT,sha256_file,write_json
from tools import review62_build as B,emblem_footer as T,ui_build as F,ui_hook as H,eboot_text as E,menu_layout as M,review60_check as C

SHOTS=(('silver','3c44efa7-5e10-4bf4-ae7b-b9983b507032'),('gold','43d71824-34a9-491c-8d99-1dbe6c5ddd8e'))

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));r=json.loads(B.PROOF.read_text('utf8'));parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Candidate metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Candidate output changed')
 for name in set(parent['outputs'])-B.CHANGED:
  if b['outputs'][name]!=parent['outputs'][name]:raise ValueError('Unrelated inherited file changed')
 if b['mapping']!=parent['mapping']or b['widths']!=parent['widths']:raise ValueError('Font mapping/advances changed')
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();emblems=T.verify(elf,b);rd=H._reader(elf,H._headers(elf)[2]);hook=b['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes']);count=0
 for filename in('review58_verified_0.5.58.json','review57_verified_0.5.57.json','review56_verified_0.5.56.json'):
  for c in json.loads((ROOT/'work/ui'/filename).read_text('utf8'))['hook']['cases']:
   en=bytes.fromhex(c['encoded_hex']);ptr,_=runner.run(bytes.fromhex(c['key_hex'])+b'\0')
   if ptr is None or rd(ptr,len(en)+1)!=en+b'\0':raise ValueError('Inherited lookup regressed')
   count+=1
 from tools import review61_layout
 for c in review61_layout.hook_entries(H.PREPARED.read_bytes(),b['mapping']):
  ptr,_=runner.run(c['key']+b'\0')
  if ptr is None or rd(ptr,len(c['english'])+1)!=c['english']+b'\0':raise ValueError('Name-entry separator regressed')
 heading=C.headings(elf,b)
 r.update(emblems=emblems,emblem_catalog_sha256=sha256_file(T.DEST),inherited_lookup_cases=count,inherited_heading_cases=heading['native_encoding_cases'],
  fresh_source_widget_comparisons=json.loads(B.P.PROOF.read_text('utf8'))['fresh_source_widget_comparisons'],
  inherited_ui_archive_unchanged=True,full_font_archive_unchanged=True,stage_and_voices_unchanged=True,runtime_verified=False)
 return b,r

def preview(b):
 import numpy as np
 from PIL import Image,ImageDraw,ImageFont
 atlas=F.atlas((B.OUTPUT/'font_1.bin').read_bytes());inverse={v:k for k,v in b['mapping'].items()};page=Image.new('RGB',(1280,730),'#082b25');d=ImageDraw.Draw(page)
 label=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18);d.text((18,12),'0.5.62 — five emblem footers, original font and 28px quad; constructed preview, live check pending',font=label,fill='white')
 def draw(en,x,y,color='black',native=False):
  raw=M.encode(dict(en=en,**({'font_style':'native-label'}if native else{})),b['mapping'])
  for token in H.tokens(raw):
   code=token.hex();cx,cy=F.cell_xy(code);tile=atlas[cy:cy+32,cx:cx+32]
   for mask,ink in ((tile>>8,'#000000'),(tile&255,color)):
    alpha=Image.fromarray(mask.astype('uint8')).resize((28,28),Image.Resampling.LANCZOS);page.paste(Image.new('RGB',(28,28),ink),(round(x),round(y)),alpha)
   x+=b['widths'].get(inverse.get(code,''),32)*28/32
 for row in T.rows():
  top=60+row['index']*128;d.rectangle((66,top,1220,top+96),fill='#a1abaa',outline='#d0d6d2',width=2)
  draw('Need:',187.5,top+10,'#fff16a',True);draw('Effect:',187.5,top+42,'#fff16a',True)
  draw(row['need']['en'],323,top+10);draw(row['effect']['en'],323,top+42)
 path=ROOT/'work/ui/0.5.62/emblem-footers-native-preview.png';path.parent.mkdir(parents=True,exist_ok=True);page.save(path)
 return dict(path=str(path.relative_to(ROOT)),sha256=sha256_file(path),not_live_gameplay=True)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();b,r=verify()
 print('Packaged emblem draw cases:',r['emblems']['native_draw_cases'],'inherited lookups:',r['inherited_lookup_cases'],'heading cases:',r['inherited_heading_cases'])
 if not a.apply:print('DRY RUN: no evidence written.');return
 r['preview']=preview(b);r['screenshots']=[]
 for label,ident in SHOTS:
  src=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp')/('codex-clipboard-'+ident+'.png');dst=ROOT/f'incoming/2026-12-16-emblem-footers/{label}.png';dst.parent.mkdir(parents=True,exist_ok=True)
  if dst.exists()and sha256_file(dst)!=sha256_file(src):raise ValueError('Screenshot changed')
  if not dst.exists():shutil.copyfile(src,dst)
  r['screenshots'].append(dict(label=label,path=str(dst.relative_to(ROOT)),sha256=sha256_file(dst)))
 write_json(B.PROOF,r)
if __name__=='__main__':main()
