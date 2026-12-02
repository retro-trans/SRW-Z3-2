"""Prepare an isolated RPCS3 overlap correction from certified public 0.5.51."""
import argparse,copy,json,shutil,struct
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review55_layout as R,ui_catalog as U,ui_layout_text as UI,library_build as L
from tools import ui_hook as H,eboot_text as E,battle_layout as B,title_screen as TS,eff_art as EF
from tools import srvc as S,srvc_check as SC,voice_build as V,rpw_text as RP
from tools.cpk import CPK
from tools.cpkpatch import build as cpk_build
from tools.verify_archives import compare
VERSION=R.VERSION
BASE=ROOT/'work/output/builds/0.5.51'
OUTPUT=ROOT/'work/output/builds'/VERSION
PROOF=ROOT/f'work/ui/review55_verified_{VERSION}.json'
CHANGED={'EBOOT.BIN','AIDDATAPACK.CPK','RPW_DATA.CPK','SRVC.BIN','EFFPS3.CPK'}

def dictionary(elf,b):
 read=H._reader(elf,H._headers(elf)[2]);mask,slots=struct.unpack('>II',read(H.EXT_VA+8,8));entries={}
 for i in range(mask+1):
  _,key,ptr,n,_=struct.unpack('>IIIHH',read(slots+i*16,16))
  if key:entries[read(key,n)]=(ptr,slots+i*16)
 wanted={};source=H.PREPARED.read_bytes()
 for row in U.sources():
  rid=sha256(row['text'].encode('utf8'))[:20]
  if rid not in R.CHANGES:continue
  old,new=R.CHANGES[rid]
  key=row['raw'] if row['encoding']=='cp932' else H.utf8_key(row['raw'],source)
  ptr,slot=entries[key];before=E.encode(old,b['mapping'])+b'\0';after=E.encode(new,b['mapping'])+b'\0'
  if read(ptr,len(before))!=before:raise ValueError('Public caption differs: '+rid)
  wanted[key]=(before,after,rid)
 if {v[2]for v in wanted.values()}!=set(R.CHANGES):raise ValueError('Incomplete public caption keys')
 out=bytearray(elf);spans=[];cases=[];updated={}
 for key,(before,after,rid)in wanted.items():
  ptr,slot=entries[key]
  if sum(other==ptr for other,_ in entries.values())!=1:raise ValueError('Caption payload is shared with another key')
  if len(after)>len(before):raise ValueError('Caption requires new allocation')
  if ptr in updated and updated[ptr]!=after:raise ValueError('Conflicting caption alias')
  if ptr not in updated:
   at=S.va_to_offset(elf,ptr);out[at:at+len(before)]=after+bytes(len(before)-len(after));spans.append([at,at+len(before)]);updated[ptr]=after
  cases.append(dict(id=rid,key_hex=key.hex(),encoded_hex=after.hex(),slot=slot))
 restored=bytearray(out)
 for a,z in spans:restored[a:z]=elf[a:z]
 if restored!=elf:raise ValueError('Caption patch escaped bounded payloads')
 final=bytes(out);rd=H._reader(final,H._headers(final)[2]);hook=b['executable']['ui_hook'];runner=H._Runner(final,int(hook['stub_va'],16),hook['stub_bytes'])
 for row in cases:
  ptr,steps=runner.run(bytes.fromhex(row['key_hex'])+b'\0');raw=bytes.fromhex(row['encoded_hex'])
  if ptr is None or rd(ptr,len(raw))!=raw:raise ValueError('Native caption lookup failed')
  row['native_steps']=steps
 return final,dict(cases=cases,modified_file_ranges=spans,unrelated_payloads_preserved=True)

def ui_patch(b):
 original=B.source()
 with CPK(BASE/'AIDDATAPACK.CPK')as a:old=a.read(next(e for e in a.files if e['id']==0))
 growth=len(old)-len(original);widgets={at:r for r in U.fssa_strings(old,decode=lambda raw:L.decode(raw,b['mapping']))for at in r['widget_offsets']}
 edits=[]
 for row in R.plan()['edits']:
  edit=dict(row);at=row['widget_offset']+growth;edit.update(widget_offset=at,source_sha256=sha256(widgets[at]['raw']),source_widget_sha256=sha256(old[at:at+32]));edits.append(edit)
 new,report=UI.fssa_patch(old,edits,b['mapping'],source_decode=lambda raw:L.decode(raw,b['mapping']))
 extra=len(new)-len(old);after={at-extra:r for r in U.fssa_strings(new,decode=lambda raw:L.decode(raw,b['mapping']))for at in r['widget_offsets']}
 if set(after)!=set(widgets):raise ValueError('Widget inventory changed')
 touched={r['widget_offset']:r for r in edits}
 for at,row in widgets.items():
  state=bytearray(new[at+extra:at+extra+32]);prior=old[at:at+32];edit=touched.get(at)
  if not edit:
   if row['raw']!=after[at]['raw']or state!=prior:raise ValueError('Unrelated widget changed')
  else:
   state[:4]=prior[:4]
   for field,delta,size in (('x',4,4),('y',8,4),('font_quad',19,1)):
    if field in edit:state[delta:delta+size]=prior[delta:delta+size]
   if state!=prior:raise ValueError('Native row pitch, flags or color changed')
 return new,dict(report,widgets_verified=len(widgets),target_widgets=len(touched),unrelated_widgets_preserved=len(widgets)-len(touched))

def parts(b):
 old=(BASE/'rpw.bin').read_bytes();needle=L.encode(R.PART_FULL,b['mapping'])+b'\0';raw=L.encode(R.PART_DISPLAY,b['mapping'])+b'\0'
 if old.count(needle)!=1 or len(raw)>len(needle):raise ValueError('Part-name allocation differs')
 at=old.index(needle);new=old[:at]+raw+bytes(len(needle)-len(raw))+old[at+len(needle):]
 if new[:at]+needle+new[at+len(needle):]!=old:raise ValueError('Unrelated RPW data changed')
 original=RP.load_rpw();js,_=RP.pool_of(original);_,pool=RP.pool_of(new);growth=len(new)-len(original);rows=[]
 for slot in RP.slots(original):
  if slot['chunk']!='boost-p' or slot['col']!=1:continue
  pos=slot['pointer_offset']+(growth if slot['pointer_offset']>=js['body_end']else 0);ptr=struct.unpack_from('<I',new,pos)[0]
  name=L.decode(pool[ptr:pool.index(b'\0',ptr)],b['mapping']);span=R.width(name,R.PART_QUAD)
  if span>283:raise ValueError('Complete part name exceeds column: '+name)
  rows.append(dict(record=slot['record'],name=name,width=span,quad=R.PART_QUAD,available=283))
 if len(rows)!=79:raise ValueError('Part-name inventory changed')
 return new,dict(changed_record=56,full_name=R.PART_FULL,display_name=R.PART_DISPLAY,unchanged_stats=True,name_fields=rows)

def voice(b):
 data=(BASE/'SRVC.BIN').read_bytes();elf=(BASE/'EBOOT.BIN').read_bytes();tab=S.read_table(elf,len(data));blocks=S.parse(data,tab);bank=blocks[300]
 old=V.encode('「Damn it!」',b['mapping']);text='「Hyaah!」';new=V.encode(text,b['mapping'])
 refs=[k for k,o in enumerate(bank.offs)if S.string_at(data,bank.pool+o)==old]
 if refs!=[116,120,124]:raise ValueError('Roger cue bindings changed')
 strings={bank.pool+bank.offs[116]:new};out,ntab,_=S.rebuild(data,tab,strings)
 if ntab!=tab:raise ValueError('Roger correction unexpectedly relocates voice banks')
 errors=SC.verify(elf,elf,data,out,strings)
 if errors:raise ValueError('Voice readback failed: '+str(errors))
 return out,dict(id='300:1683',text=text,line_references=refs,blocks_verified=len(blocks),cue_rule_arrays_unchanged=True,independent_readback_errors=errors)

def plan():
 b=json.loads((BASE/'build.json').read_text('utf8'));seal=json.loads((ROOT/'work/ui/local_release_0.5.51.json').read_text('utf8'))
 if sha256_file(BASE/'build.json')!=json.loads((ROOT/'work/ui/review51_verified_0.5.51.json').read_text('utf8'))['build_sha256']:raise ValueError('Public parent metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(BASE/name)!=digest:raise ValueError('Public parent changed: '+name)
 if json.loads(R.DEST.read_text('utf8'))!=R.plan():raise ValueError('Layout plan stale')
 elf,hook=dictionary((BASE/'EBOOT.BIN').read_bytes(),b);aid,ui=ui_patch(b);rpw,part=parts(b);srvc,quote=voice(b)
 raw=EF.source_members(EF._settings(),[TS.MEMBER],{TS.MEMBER:TS.SOURCE_SHA})[TS.MEMBER]
 title,pix,_,title_info=TS.render(raw,VERSION);TS.verify(raw,title,pix)
 return dict(parent=b,elf=elf,aid=aid,rpw=rpw,srvc=srvc,title=title,title_info=title_info,
  report=dict(version=VERSION,parent_version='0.5.51',parent_delivery_sha256=sha256_file(ROOT/'work/ui/local_release_0.5.51.json'),
   hook=hook,ui=ui,parts=part,voice=quote,layout=R.plan(),fonts_and_advances_unchanged=True,
   runtime_verified=False,hardware_compatibility='Unchanged RPCS3 plain-ELF route; does not include the separate CFW diagnostic.'))

def build(p):
 if OUTPUT.exists():raise ValueError('Preserve existing candidate')
 OUTPUT.mkdir(parents=True);b=copy.deepcopy(p['parent'])
 for name in b['outputs']:
  if name not in CHANGED:shutil.copyfile(BASE/name,OUTPUT/name)
 for name in ('font_1.bin','font_3.bin','STGZ3OF2.cpk'):shutil.copyfile(BASE/name,OUTPUT/name)
 for name,blob in (('EBOOT.BIN',p['elf']),('SRVC.BIN',p['srvc']),('rpw.bin',p['rpw'])):(OUTPUT/name).write_bytes(blob)
 audits={}
 for name,replacements in {'AIDDATAPACK.CPK':{0:p['aid']},'RPW_DATA.CPK':{0:p['rpw']},'EFFPS3.CPK':{TS.MEMBER:p['title']}}.items():
  with CPK(BASE/name)as arc:compressed={r['id']for r in arc.files if r['id']in replacements and r['size']!=r['extract']}
  cpk_build(BASE/name,OUTPUT/name,replacements,compress=compressed);audits[name]=compare(BASE/name,OUTPUT/name,replacements)
 b.update(version=VERSION,title_screen=p['title_info'],review55=p['report'],runtime_verified=False,layout_verified=False)
 b['executable']['output_sha256']=sha256(p['elf'])
 for name in b['outputs']:b['outputs'][name]=sha256_file(OUTPUT/name)
 b['incremental_build']=dict(parent_version='0.5.51',parent_build_sha256=sha256_file(BASE/'build.json'),archive_isolation=audits,unchanged_fonts=True)
 write_json(OUTPUT/'build.json',b)
 proof=dict(p['report'],build_sha256=sha256_file(OUTPUT/'build.json'),archive_isolation=audits,changed_output_files=sorted(CHANGED),outputs=b['outputs'])
 write_json(PROOF,proof)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan()
 print('Source-bound widget edits:',p['report']['ui']['target_widgets'],'of',p['report']['ui']['widgets_verified'])
 print('Native dictionary cases:',len(p['report']['hook']['cases']),'Part names:',len(p['report']['parts']['name_fields']),'Voice banks:',p['report']['voice']['blocks_verified'])
 print('Longest part name width:',max(r['width']for r in p['report']['parts']['name_fields']),'of 283px; font archives unchanged.')
 if a.apply:build(p);print('Built',VERSION,'without installation or publication.')
 else:print('DRY RUN: no game build written.')
if __name__=='__main__':main()
