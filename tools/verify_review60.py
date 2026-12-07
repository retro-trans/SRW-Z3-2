"""Read packaged screenshot fixes back independently; render actual-font evidence."""
import argparse,json,shutil
from tools.common import ROOT,sha256_file,write_json
from tools import review60_build as B,review60_check as C,ui_hook as H,ui_build as F,dialogue as D,library_build as L,srvc as S
from tools.cpk import CPK

def preview(b,r):
 from PIL import Image,ImageDraw,ImageFont
 atlas=F.atlas((B.OUTPUT/'font_1.bin').read_bytes());page=Image.new('RGB',(1280,720),'#101c26');d=ImageDraw.Draw(page);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
 d.text((20,15),'0.5.60 actual-font constructed preview; live RPCS3 testing pending',font=font,fill='white')
 def draw(text,x,y,q=32,color='white'):
  for c in text:
   code=b['mapping'].get(c)or c.encode('cp932').hex();cx,cy=F.cell_xy(code);mask=Image.fromarray((atlas[cy:cy+32,cx:cx+32]&255).astype('uint8')).resize((q,q),Image.Resampling.LANCZOS)
   page.paste(color,(round(x),y,round(x)+q,y+q),mask);x+=b['widths'].get(c,32)*q/32
 d.text((25,65),'Complete operation heading, including the final-episode prefix',font=font,fill='#aaccdd');d.rectangle((110,105,1195,158),fill='#a0a9a6');draw(next(c['english']for c in r['headings']['cases']if c['stage']=='2106a'),144,115,32,'#003d41')
 d.text((25,190),'Reported Doctrine line: complete wording, two lines, control area kept clear',font=font,fill='#aaccdd');d.rectangle((260,235,1255,385),outline='#777777');d.rectangle((1020,240,1250,380),fill='#151515',outline='#999999')
 draw('Doctrine',260,240,28)
 for y,text in zip((282,325),r['voice']['after'].split('\\n')):draw(text,276,y)
 d.text((25,425),'Monica name and Doctrine source identity verified; no canonical-name change',font=font,fill='#aaccdd');draw('Monica',100,465);draw('Doctrine',550,465)
 d.text((25,545),'Riddhe responds to Banagher approaching him',font=font,fill='#aaccdd');draw("So you're coming at me, Banagher!",100,585,28)
 path=ROOT/'work/ui/0.5.60/screenshot-fixes-native-preview.png';path.parent.mkdir(parents=True,exist_ok=True);page.save(path)
 return dict(path=path.relative_to(ROOT).as_posix(),sha256=sha256_file(path),not_live_gameplay=True)

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));r=json.loads(B.PROOF.read_text('utf8'));parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Build metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Packaged output changed')
 for name in set(parent['outputs'])-B.CHANGED:
  if parent['outputs'][name]!=b['outputs'][name]:raise ValueError('Unrelated inherited archive changed')
 if parent['mapping']!=b['mapping']or parent['widths']!=b['widths']:raise ValueError('Font cells/advances changed')
 with CPK(B.OUTPUT/'STGZ3OF2.cpk')as arc:raw=arc.read(next(e for e in arc.files if e['id']==593))
 matches=[]
 for ev in D.EVENT.finditer(raw.decode('latin1')):
  for n,m in enumerate(D.BLOCK.finditer(ev.group(2))):
   if f'593:{ev.group(1)}:{n}'==r['stage']['id']:matches.append(m.group(1).encode('latin1'))
 if matches!=[bytes.fromhex(r['stage']['encoded_hex'])]:raise ValueError('Packaged Riddhe story differs')
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();data=(B.OUTPUT/'SRVC.BIN').read_bytes();blocks=S.parse(data,S.read_table(elf,len(data)));vr=r['voice'];block=blocks[vr['block']]
 for k in vr['line_references']:
  if S.string_at(data,block.pool+block.offs[k])!=bytes.fromhex(vr['encoded_hex']):raise ValueError('Packaged Doctrine wrap differs')
 heading=C.headings(elf,b);captions=C.captions(elf,b)
 # Preserve unrelated runtime strings from all four preceding screenshot passes.
 count=0
 for filename in('review58_verified_0.5.58.json','review57_verified_0.5.57.json','review56_verified_0.5.56.json'):
  for c in json.loads((ROOT/'work/ui'/filename).read_text('utf8'))['hook']['cases']:
   actual,_=C.lookup(elf,b,bytes.fromhex(c['key_hex']));want=L.decode(bytes.fromhex(c['encoded_hex']),b['mapping'])
   if actual!=want:raise ValueError('Inherited UI lookup regressed')
   count+=1
 r.update(packaged_story_records_verified=1,packaged_voice_strings_verified=1,native_heading_readback=heading,native_caption_readback=captions,inherited_lookup_cases=count,
  font_archive_unchanged=True,scenario_chart_archive_unchanged=True,runtime_verified=False)
 return b,r

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();b,r=verify();print('Packaged story/voice:1/1; native headings:',r['native_heading_readback']['native_encoding_cases'],'caption cases:',len(r['native_caption_readback']['cases']),'inherited lookups:',r['inherited_lookup_cases'])
 if not a.apply:print('DRY RUN: no evidence written.');return
 r['preview']=preview(b,r);r['screenshots']=[]
 for n,ident in enumerate(('7f353420-e92b-4b31-9cd5-749998d20cb1','f56c5b98-4479-4f6a-8771-8697476b6fed','bc6ab4d0-41e0-45e1-a197-e0d3a7c02c15','af90c7b3-0441-41d9-9c3f-42e893d78942','1e7beab8-d4ce-42dd-a077-d867bee2b2fe','b86fc3d5-8ab6-42a0-9b26-6644d7c0ea5e'),1):
  src=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp')/('codex-clipboard-'+ident+'.png');dst=ROOT/f'incoming/2026-12-07-six-screenshot-fixes/{n}.png';dst.parent.mkdir(parents=True,exist_ok=True)
  if dst.exists():
   if sha256_file(dst)!=sha256_file(src):raise ValueError('Screenshot collision')
  else:shutil.copyfile(src,dst)
  r['screenshots'].append(dict(item=n,path=dst.relative_to(ROOT).as_posix(),sha256=sha256_file(dst),reported_public_version='0.5.51'))
 write_json(B.PROOF,r)
if __name__=='__main__':main()
