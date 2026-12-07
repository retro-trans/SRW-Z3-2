"""Compile screenshot wording/wrap fixes and every native operation heading."""
import argparse,copy,json,shutil,subprocess
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review59_build as P,review60_text as T,review60_check as C,stage_heading as SH,relocated_text as RT,ui_hook as H,srvc as S,srvc_check as SC
from tools import voice_build as V,battle_caption as BC,battle_caption_check as BCC,library_build as L,eboot_text as E,dialogue_build as DB,dialogue as D,dialogue_layout as DL,title_screen as TS,eff_art as EF
from tools.cpk import CPK
from tools.cpkpatch import build as cpk_build
from tools.verify_archives import compare
VERSION=T.VERSION;BASE=P.OUTPUT;OUTPUT=ROOT/'work/output/builds'/VERSION;PROOF=ROOT/f'work/ui/review60_verified_{VERSION}.json'
CHANGED={'EBOOT.BIN','SRVC.BIN','STGZ3OF2.SDAT','EFFPS3.CPK'}

def previous(path):return json.loads(subprocess.check_output(['git','show','7f8eea1:'+path],cwd=ROOT).decode('utf8'))

def stage(b):
 rid=T.RID;entry=DB.translations()[rid];oldentry=previous('work/translation/en/dialogue/dlg_2084_04.json')['rows'][rid];record=next(r for r in D.records(593)if r['id']==rid)
 if entry['sha']!=record['sha']or entry['sha']!=oldentry['sha']:raise ValueError('Story source changed')
 measure=lambda c:b['widths'].get(c,32);res=E.resolver();old=DB.render(oldentry,record,res,measure);new=DB.render(entry,record,res,measure);mapping=DL.mapping_for(rid,b['mapping']);was=DB.encode(old,mapping);blob=DB.encode(new,mapping)
 if D.CODES.findall(new)!=D.CODES.findall(record['jp'])or new.count('《')!=record['jp'].count('《')or not DB.lua_safe(blob):raise ValueError('Story controls changed')
 with CPK(BASE/'STGZ3OF2.cpk')as arc:raw=arc.read(next(e for e in arc.files if e['id']==593))
 matches=[]
 for ev in D.EVENT.finditer(raw.decode('latin1')):
  for n,m in enumerate(D.BLOCK.finditer(ev.group(2))):
   if f'593:{ev.group(1)}:{n}'==rid:matches.append((ev.start(2)+m.start(1),ev.start(2)+m.end(1)))
 if len(matches)!=1:raise ValueError('Story block identity changed')
 a,z=matches[0]
 if raw[a:z]!=was:raise ValueError('Parent compiled Riddhe differs')
 out=raw[:a]+blob+raw[z:]
 return {593:out},dict(id=rid,source_sha=entry['sha'],before=old,after=new,encoded_hex=blob.hex(),unrelated_script_bytes_preserved=True)

def voice(elf,b):
 sid=T.VOICE;text=V.expanded(V.translations(),E.resolver())[sid];old=previous('work/translation/en/voice_text/voice/g177.json')['lines'][sid]['en'];old=L.expand(old,E.resolver())
 data=(BASE/'SRVC.BIN').read_bytes();tab=S.read_table(elf,len(data));blocks=S.parse(data,tab);original,oe=S.load_prepared();source=S.parse(original,S.read_table(oe,len(original)));mid,off=map(int,sid.split(':'));indices=[i for i,n in enumerate(source[mid].offs)if n==off];locations={blocks[mid].pool+blocks[mid].offs[k]for k in indices}
 if not indices or len(locations)!=1:raise ValueError('Voice cue sharing changed')
 at=locations.pop();expected=BC.encode(old,b['mapping']);raw=BC.encode(text,b['mapping'])
 if S.string_at(data,at)!=expected:raise ValueError('Parent compiled voice differs')
 widths=[sum(b['widths'].get(c,32)for c in line)for line in text.split('\\n')]
 if len(widths)!=2 or max(widths)>740 or text.replace('\\n',' ').split()!=old.replace('\\n',' ').split():raise ValueError('Voice line wrap drops words or crosses the control panel')
 out,nt,_=S.rebuild(data,tab,{at:raw});final=S.patch_table(elf,tab,nt);errors=SC.verify(elf,final,data,out,{at:raw})
 if errors:raise ValueError('Voice isolation/readback failed')
 return final,out,dict(id=sid,block=mid,line_references=indices,before=old,after=text,encoded_hex=raw.hex(),row_units=widths,blocks_verified=len(blocks),cue_and_rule_arrays_preserved=True)

def plan():
 b=json.loads((BASE/'build.json').read_text('utf8'));seal=json.loads((ROOT/'work/ui/local_release_0.5.59.json').read_text('utf8'))
 if sha256_file(P.PROOF)!=seal['final_readback_sha256']or json.loads(P.PROOF.read_text('utf8'))['build_sha256']!=sha256_file(BASE/'build.json'):raise ValueError('Parent seal changed')
 for name,digest in b['outputs'].items():
  if sha256_file(BASE/name)!=digest:raise ValueError('Parent output changed: '+name)
 entries=SH.hook_entries(H.PREPARED.read_bytes(),b['mapping']);elf,hook=RT.append((BASE/'EBOOT.BIN').read_bytes(),b['executable']['ui_hook']['table'],entries)
 elf,srvc,vr=voice(elf,b);members,st=stage(b);headings=C.headings(elf,b);captions=C.captions(elf,b)
 allcaptions=BCC.verify(elf,b,BC.entries(V.expanded(V.translations(),E.resolver()),b['mapping']))
 raw=EF.source_members(EF._settings(),[TS.MEMBER],{TS.MEMBER:TS.SOURCE_SHA})[TS.MEMBER];title,pix,_,info=TS.render(raw,VERSION);TS.verify(raw,title,pix)
 report=dict(version=VERSION,parent_version='0.5.59',hook=hook,headings=headings,captions=captions,all_caption_regression=allcaptions,stage=st,voice=vr,
  font_archive_and_advances_unchanged=True,monica_canonical_name_unchanged='Monica',runtime_verified=False,
  source_reviews={name:json.loads((ROOT/'work/ui'/name).read_text('utf8'))for name in('review60_riddhe_meaning.json','review60_doctrine_meaning.json','review60_monica_identity.json')})
 return dict(parent=b,elf=elf,srvc=srvc,stage=members,title=title,title_info=info,report=report)

def build(p):
 if OUTPUT.exists():raise ValueError('Preserve candidate')
 OUTPUT.mkdir(parents=True);b=copy.deepcopy(p['parent']);audits={}
 for name in b['outputs']:
  if name not in CHANGED:shutil.copyfile(BASE/name,OUTPUT/name)
 for name in('font_1.bin','font_3.bin','rpw.bin'):shutil.copyfile(BASE/name,OUTPUT/name)
 (OUTPUT/'EBOOT.BIN').write_bytes(p['elf']);(OUTPUT/'SRVC.BIN').write_bytes(p['srvc'])
 for name,replacements in(('STGZ3OF2.cpk',p['stage']),('EFFPS3.CPK',{TS.MEMBER:p['title']})):
  with CPK(BASE/name)as arc:compressed={r['id']for r in arc.files if r['id']in replacements and r['size']!=r['extract']}
  cpk_build(BASE/name,OUTPUT/name,replacements,compress=compressed);audits[name]=compare(BASE/name,OUTPUT/name,replacements)
 npdata=json.loads((ROOT/'config/tengoku.json').read_text('utf8'))['offline_sdat_tool'];cpk=OUTPUT/'STGZ3OF2.cpk';sdat=OUTPUT/'STGZ3OF2.SDAT';back=OUTPUT/'stage-roundtrip.cpk'
 subprocess.run([npdata,'-e',str(cpk),str(sdat)]+DB.NPDATA_ENCRYPT,check=True,capture_output=True);subprocess.run([npdata,'-d',str(sdat),str(back),'0'],check=True,capture_output=True)
 if sha256_file(cpk)!=sha256_file(back):raise ValueError('Stage SDAT roundtrip failed')
 back.unlink();b.update(version=VERSION,title_screen=p['title_info'],review60=p['report'],runtime_verified=False,layout_verified=False);b['executable']['output_sha256']=sha256(p['elf'])
 for key in('entries','used_bytes','ext_size','headroom_bytes'):b['executable']['ui_hook']['table'][key]=p['report']['hook'][key]
 for name in b['outputs']:b['outputs'][name]=sha256_file(OUTPUT/name)
 b['incremental_build']=dict(parent_version='0.5.59',parent_build_sha256=sha256_file(BASE/'build.json'),archive_isolation=audits,sdat_roundtrip=True)
 write_json(OUTPUT/'build.json',b);write_json(PROOF,dict(p['report'],build_sha256=sha256_file(OUTPUT/'build.json'),archive_isolation=audits,outputs=b['outputs']))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan();r=p['report']
 print(VERSION,'native heading cases',r['headings']['native_encoding_cases'],'distinct keys',r['headings']['unique_keys'],'caption cases',len(r['captions']['cases']));print('Story:',r['stage']['after']);print('Voice wrap:',r['voice']['after'],r['voice']['row_units'])
 if a.apply:build(p);print('Built/read back; no installation or publication.')
 else:print('DRY RUN: no build written.')
if __name__=='__main__':main()
