"""Independent archive/body readback and actual-font Scenario Chart evidence."""
import argparse,json,struct
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review59_build as B,scenario_chart as T,scenario_chart_source as S,scenario_chart_check as C,library_build as L,ui_hook as H,ui_build as F
from tools import battle_caption as BC,battle_caption_check as BCC,voice_build as V,eboot_text as E,srvc
from tools.cpk import CPK

def preview(b,rows):
 from PIL import Image,ImageDraw,ImageFont
 atlas=F.atlas((B.OUTPUT/'font_1.bin').read_bytes());paths=[];label=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
 samples=[next(r for r in rows if r['id']=='chart:5:2001'),max(rows,key=lambda r:(r['lines'],len(r['english']))),next(r for r in rows if r['id']=='chart:5:2104')]
 for index,row in enumerate(samples):
  image=Image.new('RGB',(1280,720),'#3a130e');draw=ImageDraw.Draw(image)
  draw.text((20,20),'0.5.59 actual-font constructed preview; live gameplay pending',font=label,fill='white')
  draw.text((192,140),row['id']+' / '+next(r['title_en']or'Route Choice'for r in S.source_records()if r['id']==row['id']),font=label,fill='white')
  draw.rectangle((100,200,1180,690),outline='#a6a3a1');draw.line((1128,215,1128,665),fill='#555555')
  for n,line in enumerate(row['text'].split('\n')):
   x,y=192,224+n*T.PITCH
   for ch in line:
    code=b['mapping'].get(ch)or ch.encode('cp932').hex();cx,cy=F.cell_xy(code)
    mask=Image.fromarray((atlas[cy:cy+32,cx:cx+32]&255).astype('uint8')).resize(T.QUAD,Image.Resampling.LANCZOS)
    image.paste('white',(round(x),y,round(x)+T.QUAD[0],y+T.QUAD[1]),mask);x+=b['widths'].get(ch,32)*T.QUAD[0]/32
  dest=ROOT/f'work/ui/0.5.59/chart-{index+1}.png';dest.parent.mkdir(parents=True,exist_ok=True);image.save(dest)
  paths.append(dict(path=dest.relative_to(ROOT).as_posix(),sha256=sha256_file(dest),id=row['id'],not_live_gameplay=True))
 return paths

def verify():
 b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));r=json.loads(B.PROOF.read_text('utf8'));parent=json.loads((B.BASE/'build.json').read_text('utf8'))
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Build metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(B.OUTPUT/name)!=digest:raise ValueError('Compiled output changed: '+name)
 for name in set(parent['outputs'])-B.CHANGED:
  if parent['outputs'][name]!=b['outputs'][name]:raise ValueError('Unrelated output changed')
 if parent['mapping']!=b['mapping']or parent['widths']!=b['widths']:raise ValueError('Font mapping/advances changed')
 for file in r['translation_files']:
  if sha256_file(ROOT/file['path'])!=file['sha256']:raise ValueError('Translations changed after build')
 sources=S.source_records();source_by={s['id']:s for s in sources};compiled={r['id']:r for r in r['chart_rows']};members={};checked=[]
 with CPK(B.OUTPUT/'KDATAPS3.CPK')as arc:
  for mid in(4,5):
   data=members[mid]=arc.read(next(e for e in arc.files if e['id']==mid));pos=0
   for source in(s for s in sources if s['member_id']==mid):
    key=data[pos:pos+4].decode('ascii');reserved,nxt,flags=struct.unpack_from('>III',data,pos+4);end=nxt or len(data);body=data[pos+16:end];nul=body.find(b'\0')
    if (key,reserved,flags)!=(source['stage_key'],0,0xffffffff)or end%32 or nul<0 or any(body[nul:]):raise ValueError('Compiled chart header/padding differs')
    raw=body[:nul];actual=L.decode(raw,b['mapping']);want=compiled[source['id']]
    if sha256(raw)!=want['encoded_sha256']or actual!=want['text']:raise ValueError('Compiled synopsis differs')
    if actual.replace('\u3000','').replace('\n',' ').split()!=want['english'].split():raise ValueError('Words lost in chart wrap')
    if pos!=want['record_offset']or nxt!=want['next_offset']:raise ValueError('Compiled record order differs')
    checked.append(source['id']);pos=end
   if pos!=len(data):raise ValueError('Compiled table has unexpected tail')
 if set(checked)!=set(source_by):raise ValueError('Incomplete summary readback')
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();native=C.verify(elf,members,r['chart_rows'],b)
 rows=BC.entries(V.expanded(V.translations(),E.resolver()),b['mapping']);caption=BCC.verify(elf,b,rows)
 data=(B.OUTPUT/'SRVC.BIN').read_bytes();blocks=srvc.parse(data,srvc.read_table(elf,len(data)))
 for row in r['voice']['strings']:
  block=blocks[row['block']]
  for k in row['line_references']:
   if srvc.string_at(data,block.pool+block.offs[k])!=bytes.fromhex(row['key_hex']):raise ValueError('Packaged caption key differs')
 runner=H._Runner(elf,int(b['executable']['ui_hook']['stub_va'],16),b['executable']['ui_hook']['stub_bytes']);read=H._reader(elf,H._headers(elf)[2]);count=0
 for file in('review58_verified_0.5.58.json','review57_verified_0.5.57.json','review56_verified_0.5.56.json'):
  for row in json.loads((ROOT/'work/ui'/file).read_text('utf8'))['hook']['cases']:
   raw=bytes.fromhex(row['encoded_hex']);ptr,_=runner.run(bytes.fromhex(row['key_hex'])+b'\0')
   if ptr is None or read(ptr,len(raw)+1)!=raw+b'\0':raise ValueError('Inherited lookup regressed')
   count+=1
 r.update(packaged_summaries_verified=len(checked),packaged_caption_keys_verified=len(r['voice']['strings']),native_chart_readback=native,
  native_caption_readback=caption,inherited_native_lookup_cases=count,font_archive_unchanged=True,runtime_verified=False)
 return b,r

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();b,r=verify()
 print('Verified',r['packaged_summaries_verified'],'summaries;',r['native_chart_readback']['native_stage_variants'],'stage bindings;',r['packaged_caption_keys_verified'],'caption keys;',r['inherited_native_lookup_cases'],'inherited lookups')
 if a.apply:r['previews']=preview(b,r['chart_rows']);write_json(B.PROOF,r)
 else:print('DRY RUN: no evidence written.')
if __name__=='__main__':main()
