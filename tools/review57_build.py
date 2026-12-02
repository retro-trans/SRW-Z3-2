"""Incrementally carry sealed 0.5.56; change only compact-card UI and title."""
import argparse,copy,json,shutil,struct
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review57_layout as T,review56_build as P,ui_hook as H,srvc as S
from tools import ui_layout_text as UI,ui_catalog as U,battle_layout as B,library_build as L,title_screen as TS,eff_art as EF
from tools.cpk import CPK
from tools.cpkpatch import build as cpk_build
from tools.verify_archives import compare
VERSION=T.VERSION;BASE=P.OUTPUT;OUTPUT=ROOT/'work/output/builds'/VERSION;PROOF=ROOT/f'work/ui/review57_verified_{VERSION}.json'
CHANGED={'EBOOT.BIN','AIDDATAPACK.CPK','EFFPS3.CPK'}

def executable(elf,b):
 rd=H._reader(elf,H._headers(elf)[2]);before=H.slot_map(rd);mask,slots=struct.unpack('>II',rd(H.EXT_VA+8,8));locations={}
 for i in range(mask+1):
  _,kp,_,n,_=struct.unpack('>IIIHH',rd(slots+i*16,16))
  if kp:locations[rd(kp,n)]=slots+i*16
 table=b['executable']['ui_hook']['table'];cursor=(table['used_bytes']+15)&~15;out=bytearray(elf);spans=[];cases=[]
 def put(va,raw):
  at=S.va_to_offset(elf,va);out[at:at+len(raw)]=raw;spans.append((at,at+len(raw)))
 for row in T.hook_entries(H.PREPARED.read_bytes(),b['mapping']):
  key,en=row['key'],row['english']
  if key not in before or H.extent(key+b'\0')!=len(key)or H.check_english(key,en):raise ValueError('Card lookup source changed')
  raw=en+b'\0'
  if cursor+len(raw)>table['ext_size']or any(rd(H.EXT_VA+cursor,len(raw))):raise ValueError('No dictionary headroom')
  put(H.EXT_VA+cursor,raw);put(locations[key]+8,struct.pack('>I',H.EXT_VA+cursor));cursor+=len(raw)
  cases.append(dict(id=row['id'],key_hex=key.hex(),encoded_hex=en.hex()))
 restored=bytearray(out)
 for a,z in spans:restored[a:z]=elf[a:z]
 if restored!=elf:raise ValueError('Unrelated executable byte changed')
 final=bytes(out);read=H._reader(final,H._headers(final)[2]);after=H.slot_map(read);keys={bytes.fromhex(c['key_hex'])for c in cases}
 for key,ptr in before.items():
  if key not in keys and after[key]!=ptr:raise ValueError('Unrelated dictionary key changed')
 hook=b['executable']['ui_hook'];runner=H._Runner(final,int(hook['stub_va'],16),hook['stub_bytes'])
 for c in cases:
  ptr,steps=runner.run(bytes.fromhex(c['key_hex'])+b'\0');en=bytes.fromhex(c['encoded_hex'])
  if ptr is None or read(ptr,len(en)+1)!=en+b'\0':raise ValueError('Native compact-card lookup failed')
  c['native_steps']=steps
 return final,dict(cases=cases,entries=len(after),used_bytes=cursor,ext_size=table['ext_size'],headroom_bytes=table['ext_size']-cursor,
  modified_file_ranges=spans,unrelated_keys_preserved=len(before)-len(keys))

def plan():
 b=json.loads((BASE/'build.json').read_text('utf8'));seal=json.loads((ROOT/'work/ui/local_release_0.5.56.json').read_text('utf8'))
 if sha256_file(P.PROOF)!=seal['final_readback_sha256']or json.loads(P.PROOF.read_text('utf8'))['build_sha256']!=sha256_file(BASE/'build.json'):raise ValueError('Sealed parent metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(BASE/name)!=digest:raise ValueError('Parent output changed: '+name)
 elf,hook=executable((BASE/'EBOOT.BIN').read_bytes(),b)
 with CPK(BASE/'AIDDATAPACK.CPK')as arc:old=arc.read(next(e for e in arc.files if e['id']==0))
 growth=len(old)-len(B.source());w={at:r for r in U.fssa_strings(old,decode=lambda raw:L.decode(raw,b['mapping']))for at in r['widget_offsets']};p=T.plan();edits=[];elements=[]
 for row in p['edits']:
  e=dict(row);at=row['widget_offset']+growth;e.update(widget_offset=at,source_sha256=sha256(w[at]['raw']),source_widget_sha256=sha256(old[at:at+32]));edits.append(e)
 for row in p['element_edits']:
  e=dict(row);at=row['element_offset']+growth;e.update(element_offset=at,source_element_sha256=sha256(old[at:at+12]));elements.append(e)
 aid,ui=UI.fssa_patch(old,edits,b['mapping'],elements,source_decode=lambda raw:L.decode(raw,b['mapping']))
 raw=EF.source_members(EF._settings(),[TS.MEMBER],{TS.MEMBER:TS.SOURCE_SHA})[TS.MEMBER];title,pix,_,info=TS.render(raw,VERSION);TS.verify(raw,title,pix)
 return dict(parent=b,elf=elf,aid=aid,title=title,title_info=info,report=dict(version=VERSION,parent_version='0.5.56',hook=hook,ui=ui,layout=p,
  native_counters=T.native_counters(elf),fonts_and_advances_unchanged=True,runtime_verified=False))

def build(p):
 if OUTPUT.exists():raise ValueError('Preserve existing candidate')
 OUTPUT.mkdir(parents=True);b=copy.deepcopy(p['parent'])
 for name in b['outputs']:
  if name not in CHANGED:shutil.copyfile(BASE/name,OUTPUT/name)
 for name in ('font_1.bin','font_3.bin','rpw.bin','STGZ3OF2.cpk'):shutil.copyfile(BASE/name,OUTPUT/name)
 (OUTPUT/'EBOOT.BIN').write_bytes(p['elf']);audits={}
 for name,replacements in {'AIDDATAPACK.CPK':{0:p['aid']},'EFFPS3.CPK':{TS.MEMBER:p['title']}}.items():
  with CPK(BASE/name)as arc:compressed={r['id']for r in arc.files if r['id']in replacements and r['size']!=r['extract']}
  cpk_build(BASE/name,OUTPUT/name,replacements,compress=compressed);audits[name]=compare(BASE/name,OUTPUT/name,replacements)
 b.update(version=VERSION,title_screen=p['title_info'],review57=p['report'],runtime_verified=False,layout_verified=False)
 b['executable']['output_sha256']=sha256(p['elf'])
 for key in ('entries','used_bytes','ext_size','headroom_bytes'):b['executable']['ui_hook']['table'][key]=p['report']['hook'][key]
 for name in b['outputs']:b['outputs'][name]=sha256_file(OUTPUT/name)
 b['incremental_build']=dict(parent_version='0.5.56',parent_build_sha256=sha256_file(BASE/'build.json'),archive_isolation=audits,
  inherited_stage_cpk_sha256=sha256_file(OUTPUT/'STGZ3OF2.cpk'),sdat_unchanged=True)
 write_json(OUTPUT/'build.json',b);write_json(PROOF,dict(p['report'],build_sha256=sha256_file(OUTPUT/'build.json'),archive_isolation=audits,outputs=b['outputs']))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan()
 print('Bound widgets:',p['report']['ui']['widgets'],'native lookups:',len(p['report']['hook']['cases']),'native numeric cases:',len(p['report']['native_counters']))
 if a.apply:build(p);print('Built',VERSION,'without installation or publication.')
 else:print('DRY RUN: no build written.')
if __name__=='__main__':main()
