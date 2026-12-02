"""Carry sealed 0.5.55 and correct six screenshot issues; dry run first."""
import argparse,copy,json,struct,shutil,subprocess
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review56_text as T,review55_build as P,ui_hook as H,ui_runtime as R,srvc as S
from tools import dialogue as D,dialogue_build as DB,dialogue_layout as DL,library_build as L,eboot_text as E
from tools import ui_catalog as U,ui_layout_text as UI,battle_layout as B,title_screen as TS,eff_art as EF
from tools.library_text import GLOSSARY,Resolver
from tools.cpk import CPK
from tools.cpkpatch import build as cpk_build
from tools.verify_archives import compare
VERSION=T.VERSION;BASE=ROOT/'work/output/builds/0.5.55';OUTPUT=ROOT/'work/output/builds'/VERSION
PROOF=ROOT/f'work/ui/review56_verified_{VERSION}.json'
CHANGED={'EBOOT.BIN','AIDDATAPACK.CPK','STGZ3OF2.SDAT','EFFPS3.CPK'}

def executable(elf,b):
 rd=H._reader(elf,H._headers(elf)[2]);before=H.slot_map(rd);mask,slots=struct.unpack('>II',rd(H.EXT_VA+8,8));occupied=set();locations={}
 for i in range(mask+1):
  _,kp,_,n,_=struct.unpack('>IIIHH',rd(slots+i*16,16))
  if kp:occupied.add(i);locations[rd(kp,n)]=slots+i*16
 table=b['executable']['ui_hook']['table'];cursor=(table['used_bytes']+15)&~15;out=bytearray(elf);spans=[];changed=set();cases=[]
 def put(va,raw):
  at=S.va_to_offset(elf,va);out[at:at+len(raw)]=raw;spans.append((at,at+len(raw)))
 def allocate(raw):
  nonlocal cursor
  if cursor+len(raw)>table['ext_size']or any(rd(H.EXT_VA+cursor,len(raw))):raise ValueError('Dictionary extension unavailable')
  p=H.EXT_VA+cursor;put(p,raw);cursor+=len(raw);return p
 for row in T.hook_entries(H.PREPARED.read_bytes(),b['mapping']):
  key,en=row['key'],row['english']
  if H.extent(key+b'\0')!=len(key)or H.check_english(key,en):raise ValueError('Invalid review56 key')
  if key in before:
   location=locations[key];changed.add(key)
   if rd(before[key],len(en)+1)==en+b'\0':
    cases.append(dict(id=row['id'],key_hex=key.hex(),encoded_hex=en.hex()));continue
   if not row['id'].startswith('review56:faction:'):raise ValueError('Conflicting existing part lookup')
  else:
   h=H.fnv1a(key);i=h&mask
   while i in occupied:i=(i+1)&mask
   occupied.add(i);location=slots+i*16;put(location,struct.pack('>IIIHH',h,allocate(key+b'\0'),0,len(key),0))
  put(location+8,struct.pack('>I',allocate(en+b'\0')));cases.append(dict(id=row['id'],key_hex=key.hex(),encoded_hex=en.hex()))
 runtime=T.runtime_plan(b['mapping']);pointers={name:allocate(raw)for name,raw in runtime['payloads']}
 for row in runtime['pointers']:
  if rd(row['va'],4)!=struct.pack('>I',row['old']):raise ValueError('Gold TOC source changed')
  put(row['va'],struct.pack('>I',pointers[row['id']]))
 restored=bytearray(out)
 for a,z in spans:restored[a:z]=elf[a:z]
 if restored!=elf:raise ValueError('Unrelated executable bytes changed')
 final=bytes(out);read=H._reader(final,H._headers(final)[2]);after=H.slot_map(read);hook=b['executable']['ui_hook'];runner=H._Runner(final,int(hook['stub_va'],16),hook['stub_bytes'])
 for key,ptr in before.items():
  if key not in changed and after[key]!=ptr:raise ValueError('Unrelated lookup changed')
 for c in cases:
  ptr,steps=runner.run(bytes.fromhex(c['key_hex'])+b'\0');en=bytes.fromhex(c['encoded_hex'])
  if ptr is None or read(ptr,len(en)+1)!=en+b'\0':raise ValueError('Native footer/name lookup differs')
  c['native_steps']=steps
 return final,dict(cases=cases,added_keys=len(after)-len(before),entries=len(after),used_bytes=cursor,ext_size=table['ext_size'],
  headroom_bytes=table['ext_size']-cursor,unrelated_keys_preserved=len(before)-len(changed),modified_file_ranges=spans,
  payload_vas=pointers,gold=T.gold_cases(final,b['mapping']),existing_payloads_preserved=True)

def stage(b):
 active=DB.translations();res=Resolver(json.loads(GLOSSARY.read_text('utf8'))['terms']);width=lambda c:b['widths'].get(c,32)
 selected={};audits=[];links=0
 for rid,entry in active.items():
  if '《' not in entry['en']and rid!='93:t_1:51':continue
  if '《'in entry['en']:links+=1
  new=DB.render(entry,{'id':rid},res,width)
  prior=copy.deepcopy(entry)
  if rid=='93:t_1:51':prior['en']=prior['en'].replace("「Let's do this,","「et's do this,").replace('you, too.」','you, too」')
  save=DB.speech_words;DB.speech_words=lambda s:s.split(' ')
  try:old=DB.render(prior,{'id':rid},res,width)
  finally:DB.speech_words=save
  if any(line.count('《')!=line.count('》')for line in new.split('\n')):raise ValueError('Split native link')
  if old!=new:selected[rid]=(old,new,entry)
 members={}
 with CPK(BASE/'STGZ3OF2.cpk')as arc:
  for mid in sorted({int(k.split(':')[0])for k in selected}):
   raw=arc.read(next(e for e in arc.files if e['id']==mid));text=raw.decode('latin1');records={r['id']:r for r in D.records(mid)};edits=[];seen=set()
   for ev in D.EVENT.finditer(text):
    for n,m in enumerate(D.BLOCK.finditer(ev.group(2))):
     rid=f'{mid}:{ev.group(1)}:{n}'
     if rid not in selected:continue
     old,new,entry=selected[rid];record=records[rid]
     if record['sha']!=entry['sha']or sorted(D.CODES.findall(new))!=sorted(D.CODES.findall(record['jp']))or new.count('《')!=record['jp'].count('《'):raise ValueError('Dialogue identity/control changed')
     mapping=DL.mapping_for(rid,b['mapping']);expected=DB.encode(old,mapping);blob=DB.encode(new,mapping)
     a=ev.start(2)+m.start(1);z=ev.start(2)+m.end(1)
     if raw[a:z]!=expected or not DB.lua_safe(blob):raise ValueError('Compiled parent dialogue differs: '+rid)
     edits.append((a,z,blob));seen.add(rid);audits.append(dict(id=rid,before=old,after=new,source_sha=record['sha']))
   if seen!={k for k in selected if k.startswith(str(mid)+':')}:raise ValueError('Missing compiled block')
   out=bytearray();pos=0
   for a,z,blob in sorted(edits):out+=raw[pos:a]+blob;pos=z
   out+=raw[pos:];members[mid]=bytes(out)
 from tools import dlc_text
 _,coverage=dlc_text.check()
 if coverage['errors']or coverage['missing']:raise ValueError('DLC linked text regression')
 return members,dict(linked_dialogue_records_checked=links,changed_records=audits,members=len(members),dlc_errors=coverage['errors'],outside_target_blocks_preserved=True)

def plan():
 b=json.loads((BASE/'build.json').read_text('utf8'));seal=json.loads((ROOT/'work/ui/local_release_0.5.55.json').read_text('utf8'))
 if sha256_file(P.PROOF)!=seal['final_readback_sha256']or json.loads(P.PROOF.read_text('utf8'))['build_sha256']!=sha256_file(BASE/'build.json'):raise ValueError('Sealed parent changed')
 for name,digest in b['outputs'].items():
  if sha256_file(BASE/name)!=digest:raise ValueError('Parent output changed')
 elf,hook=executable((BASE/'EBOOT.BIN').read_bytes(),b);members,dialogue=stage(b)
 with CPK(BASE/'AIDDATAPACK.CPK')as arc:old=arc.read(next(e for e in arc.files if e['id']==0))
 growth=len(old)-len(B.source());widgets={at:r for r in U.fssa_strings(old,decode=lambda raw:L.decode(raw,b['mapping']))for at in r['widget_offsets']};edits=[]
 for row in T.layout()['edits']:
  edit=dict(row);at=row['widget_offset']+growth;edit.update(widget_offset=at,source_sha256=sha256(widgets[at]['raw']),source_widget_sha256=sha256(old[at:at+32]));edits.append(edit)
 aid,ui=UI.fssa_patch(old,edits,b['mapping'],source_decode=lambda raw:L.decode(raw,b['mapping']))
 raw=EF.source_members(EF._settings(),[TS.MEMBER],{TS.MEMBER:TS.SOURCE_SHA})[TS.MEMBER];title,pix,_,info=TS.render(raw,VERSION);TS.verify(raw,title,pix)
 return dict(parent=b,elf=elf,aid=aid,members=members,title=title,title_info=info,
  report=dict(version=VERSION,parent_version='0.5.55',hook=hook,dialogue=dialogue,ui=ui,layout=T.layout(),
   consumable_lines=T.part_lines(),fonts_and_advances_unchanged=True,runtime_verified=False))

def build(p,stage_from=None):
 if OUTPUT.exists():raise ValueError('Preserve existing candidate')
 OUTPUT.mkdir(parents=True);b=copy.deepcopy(p['parent'])
 for name in b['outputs']:
  if name not in CHANGED:shutil.copyfile(BASE/name,OUTPUT/name)
 for name in ('font_1.bin','font_3.bin','rpw.bin'):shutil.copyfile(BASE/name,OUTPUT/name)
 (OUTPUT/'EBOOT.BIN').write_bytes(p['elf']);audits={}
 for name,replacements in {'AIDDATAPACK.CPK':{0:p['aid']},'EFFPS3.CPK':{TS.MEMBER:p['title']},'STGZ3OF2.cpk':p['members']}.items():
  with CPK(BASE/name)as arc:compressed={r['id']for r in arc.files if r['id']in replacements and r['size']!=r['extract']}
  cpk_build(BASE/name,OUTPUT/name,replacements,compress=compressed);audits[name]=compare(BASE/name,OUTPUT/name,replacements)
 npdata=json.loads((ROOT/'config/tengoku.json').read_text('utf8'))['offline_sdat_tool'];cpk=OUTPUT/'STGZ3OF2.cpk';sdat=OUTPUT/'STGZ3OF2.SDAT';back=OUTPUT/'stage-roundtrip.cpk'
 if stage_from is None:
  subprocess.run([npdata,'-e',str(cpk),str(sdat)]+DB.NPDATA_ENCRYPT,check=True,capture_output=True)
 else:
  prior=json.loads((stage_from/'build.json').read_text('utf8'))
  if prior['version']!=VERSION or sha256_file(stage_from/'STGZ3OF2.cpk')!=sha256_file(cpk)or sha256_file(stage_from/'STGZ3OF2.SDAT')!=prior['outputs']['STGZ3OF2.SDAT']:raise ValueError('Refined candidate stage reuse differs')
  shutil.copyfile(stage_from/'STGZ3OF2.SDAT',sdat)
 subprocess.run([npdata,'-d',str(sdat),str(back),'0'],check=True,capture_output=True)
 if sha256_file(cpk)!=sha256_file(back):raise ValueError('SDAT roundtrip differs')
 back.unlink();b.update(version=VERSION,title_screen=p['title_info'],review56=p['report'],runtime_verified=False,layout_verified=False)
 b['review56']['consumable_lines']=[dict(r,key_hex=r['key'].hex())for r in p['report']['consumable_lines']]
 for r in b['review56']['consumable_lines']:del r['key']
 b['executable']['output_sha256']=sha256(p['elf'])
 for k in ('entries','used_bytes','ext_size','headroom_bytes'):b['executable']['ui_hook']['table'][k]=p['report']['hook'][k]
 for name in b['outputs']:b['outputs'][name]=sha256_file(OUTPUT/name)
 b['incremental_build']=dict(parent_version='0.5.55',parent_build_sha256=sha256_file(BASE/'build.json'),archive_isolation=audits,sdat_roundtrip=True)
 write_json(OUTPUT/'build.json',b);write_json(PROOF,dict(b['review56'],build_sha256=sha256_file(OUTPUT/'build.json'),archive_isolation=audits,outputs=b['outputs']))

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan();r=p['report']
 print('Source-bound consumable lines:',len(r['consumable_lines']),'Native lookups:',len(r['hook']['cases']),'Gold amounts:',len(r['hook']['gold']))
 print('Linked records checked:',r['dialogue']['linked_dialogue_records_checked'],'Changed:',len(r['dialogue']['changed_records']),'members:',r['dialogue']['members'])
 print('Microwave/faction bounds:',r['layout']['bounds'])
 for row in r['dialogue']['changed_records']:
  if row['id']in('93:t_1:51','764:t_1:9'):print(row['id'],repr(row['after']))
 if a.apply:build(p);print('Built',VERSION,'without installation or publication.')
 else:print('DRY RUN: no build written.')
if __name__=='__main__':main()
