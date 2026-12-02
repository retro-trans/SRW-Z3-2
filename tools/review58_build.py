"""Incrementally compile reviewed names and a portrait-safe location caption."""
import argparse,copy,json,shutil,struct,subprocess
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review58_text as T,review57_build as P,ui_hook as H,srvc as S
from tools import library_text as LT,library_build as L,dialogue_build as DB,dialogue as D,dialogue_layout as DL,rpw_text as RP
from tools import title_screen as TS,eff_art as EF,review32_content as C
from tools.source_text import library_fields
from tools.cpk import CPK
from tools.cpkpatch import build as cpk_build
from tools.verify_archives import compare
VERSION=T.VERSION;BASE=P.OUTPUT;OUTPUT=ROOT/'work/output/builds'/VERSION;PROOF=ROOT/f'work/ui/review58_verified_{VERSION}.json'
CHANGED={'EBOOT.BIN','RPW_DATA.CPK','EFFPS3.CPK','STGZ3OF2.SDAT','MTZKN_PT.CPK','MTZKN_RT.CPK','MTZKN_KW.CPK','SRVC.BIN'}

def executable(elf,b):
 rd=H._reader(elf,H._headers(elf)[2]);before=H.slot_map(rd);mask,slots=struct.unpack('>II',rd(H.EXT_VA+8,8));locations={}
 for i in range(mask+1):
  _,kp,_,n,_=struct.unpack('>IIIHH',rd(slots+i*16,16))
  if kp:locations[rd(kp,n)]=slots+i*16
 table=b['executable']['ui_hook']['table'];cursor=(table['used_bytes']+15)&~15;out=bytearray(elf);spans=[];cases=[]
 def put(va,raw):
  at=S.va_to_offset(elf,va);out[at:at+len(raw)]=raw;spans.append((at,at+len(raw)))
 for row in T.hook_entries(H.PREPARED.read_bytes(),b['mapping']):
  key,en=row['key'],row['english'];raw=en+b'\0'
  if key not in before or H.extent(key+b'\0')!=len(key)or H.check_english(key,en):raise ValueError('Name lookup source changed')
  if cursor+len(raw)>table['ext_size']or any(rd(H.EXT_VA+cursor,len(raw))):raise ValueError('Dictionary headroom unavailable')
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
  if ptr is None or read(ptr,len(en)+1)!=en+b'\0':raise ValueError('Native name lookup failed')
  c['native_steps']=steps
 return final,dict(cases=cases,entries=len(after),used_bytes=cursor,ext_size=table['ext_size'],headroom_bytes=table['ext_size']-cursor,
  modified_file_ranges=spans,unrelated_keys_preserved=len(before)-len(keys))

def rpw(b):
 original=RP.load_rpw();old=(BASE/'rpw.bin').read_bytes();js,pool=RP.pool_of(old);source_js,_=RP.pool_of(original);growth=len(old)-len(original)
 before=T.previous('work/translation/en/ui/rpw_names.json');after=RP.load_names();cells=[];out=bytearray(old);suffix=bytearray();placed={}
 for slot in RP.slots(original):
  was=RP.text_for(slot,before);new=RP.text_for(slot,after)
  if was==new:continue
  if slot['jp']!='アヤナミレイ' or new!='Rei Ayanami':raise ValueError('Unexpected RPW name change')
  at=slot['pointer_offset']+(growth if slot['pointer_offset']>=source_js['body_end']else 0);ptr=struct.unpack_from('<I',old,at)[0]
  raw=pool[ptr:pool.index(b'\0',ptr)]
  if raw!=L.encode(was,b['mapping']):raise ValueError('Compiled Rei name differs')
  en=L.encode(new,b['mapping'])
  if en not in placed:placed[en]=len(pool)+len(suffix);suffix+=en+b'\0'
  struct.pack_into('<I',out,at,placed[en]);cells.append(dict(id=slot['id'],pointer_offset=at,old_pointer=ptr,old=was,new=new,encoded_hex=en.hex()))
 suffix+=bytes(-len(suffix)%4);extra=len(suffix);sizes=(24,28,js['offset']+20,js['offset']+24)
 for at in sizes:struct.pack_into('<I',out,at,struct.unpack_from('<I',old,at)[0]+extra)
 out=out[:js['body_end']]+suffix+out[js['body_end']:];restored=bytearray(out[:js['body_end']]+out[js['body_end']+extra:])
 for at in sizes:restored[at:at+4]=old[at:at+4]
 for row in cells:
  at=row['pointer_offset'];restored[at:at+4]=old[at:at+4]
 if restored!=old or not cells:raise ValueError('RPW isolation/coverage failed')
 # The qualified given/full-name payloads are shared with older displays;
 # append and repoint instead of editing those shared strings in place.
 return bytes(out),dict(cells=cells,appended_pool_bytes=extra,qualified_payloads_preserved=True,unrelated_bytes_preserved=True)

def stage(b,oldres,newres):
 active=DB.translations();oldcaption=T.previous('work/translation/en/dialogue/dlg_2030_00.json')['rows'][T.CAPTION];selected={};audit=[]
 measure=lambda c:b['widths'].get(c,32)
 for rid,entry in active.items():
  if rid!=T.CAPTION and not any(k in entry['en']for k in('アヤナミレイ','サイコ・フレーム','絶対守護領域')):continue
  oldentry=oldcaption if rid==T.CAPTION else entry;record=dict(id=rid,sha=entry['sha'])
  old=DB.render(oldentry,record,oldres,measure);new=DB.render(entry,record,newres,measure)
  if old!=new:selected[rid]=(old,new,entry)
 members={}
 with CPK(BASE/'STGZ3OF2.cpk')as arc:
  for mid in sorted({int(k.split(':')[0])for k in selected}):
   raw=arc.read(next(e for e in arc.files if e['id']==mid));text=raw.decode('latin1');sources={r['id']:r for r in D.records(mid)};edits=[];seen=set()
   for ev in D.EVENT.finditer(text):
    for n,m in enumerate(D.BLOCK.finditer(ev.group(2))):
     rid=f'{mid}:{ev.group(1)}:{n}'
     if rid not in selected:continue
     old,new,entry=selected[rid];source=sources[rid]
     if source['sha']!=entry['sha']or sorted(D.CODES.findall(new))!=sorted(D.CODES.findall(source['jp']))or new.count('《')!=source['jp'].count('《'):raise ValueError('Stage identity/control changed')
     mapping=DL.mapping_for(rid,b['mapping']);was=DB.encode(old,mapping);blob=DB.encode(new,mapping);a=ev.start(2)+m.start(1);z=ev.start(2)+m.end(1)
     if raw[a:z]!=was or not DB.lua_safe(blob):raise ValueError('Compiled parent dialogue differs: '+rid)
     edits.append((a,z,blob));seen.add(rid);audit.append(dict(id=rid,source_sha=source['sha'],before=old,after=new,encoded_hex=blob.hex()))
   if seen!={k for k in selected if k.startswith(str(mid)+':')}:raise ValueError('Compiled dialogue coverage differs')
   out=bytearray();pos=0
   for a,z,blob in sorted(edits):out+=raw[pos:a]+blob;pos=z
   out+=raw[pos:];members[mid]=bytes(out)
 return members,dict(changed_records=audit,members=len(members),unrelated_script_bytes_preserved=True)

def libraries(b,oldterms,newterms):
 library=LT.load_library();entries,errors=LT.load_translations()
 if errors:raise ValueError(errors)
 oldres,newres=LT.Resolver(oldterms),LT.Resolver(newterms);targets=lambda terms:{(t['archive'],t['tengoku_id'],t['field']):row for row in terms for t in row['targets']}
 oldtargets,newtargets=targets(oldterms),targets(newterms);actors=L.load_voice_actors();members={};audit=[];measure=lambda c:b['widths'].get(c,32)
 changed_entries={name:T.previous('work/translation/en/library/'+name)['entries']for name in('pt_062.json','rt_086.json')}
 for kind,(records,_,_)in library.items():
  filename='MTZKN_'+{'pilot':'PT','robot':'RT','keyword':'KW'}[kind]+'.CPK';members[filename]={}
  with CPK(BASE/filename)as arc:
   for tid,record in records.items():
    file,entry=entries[kind][str(tid)];oldentry=changed_entries[file][str(tid)]if file in changed_entries else entry
    old=L.render(kind,tid,record,oldentry,oldres,oldtargets,actors);new=L.render(kind,tid,record,entry,newres,newtargets,actors)
    for fields in(old,new):
     for tag in('DSCR','DSC2'):fields[tag]=L.wrap(fields[tag],measure)
    changed={tag:text for tag,text in new.items()if text!=old.get(tag)}
    if not changed:continue
    raw=arc.read(next(e for e in arc.files if e['id']==tid));decoded=bytes(x if x in(0,0x5e)else x^0x5e for x in raw);_,fields=library_fields(raw);source={f['tag']:decoded[f['offset']:f['offset']+f['bytes']]for f in fields}
    for tag in changed:
     if source[tag]!=L.encode(old[tag],b['mapping']):raise ValueError('Compiled parent library differs: '+str((kind,tid,tag)))
    payload={tag:L.encode(text,b['mapping'])for tag,text in changed.items()};built=L.rebuild(raw,payload)
    members[filename][tid]=built;audit.append(dict(archive=filename,id=tid,source_sha256=sha256(raw),fields={tag:dict(text=text,encoded_hex=payload[tag].hex())for tag,text in changed.items()}))
 return members,dict(changed_members=len(audit),records=audit,unrelated_fields_preserved=True)

def voice(elf,b,oldres,newres):
 from tools import voice_build as V,srvc_check as SC
 rows=V.translations();was=V.expanded(rows,oldres);new=V.expanded(rows,newres);data=(BASE/'SRVC.BIN').read_bytes();tab=S.read_table(elf,len(data));blocks=S.parse(data,tab)
 original,original_elf=S.load_prepared();source=S.parse(original,S.read_table(original_elf,len(original)));strings={};audit=[]
 for sid in was:
  if was[sid]==new[sid]:continue
  mid,off=map(int,sid.split(':'));indices=[k for k,v in enumerate(source[mid].offs)if v==off]
  if not indices:raise ValueError('Rei voice cue no longer exists')
  locations={blocks[mid].pool+blocks[mid].offs[k]for k in indices}
  if len(locations)!=1:raise ValueError('Rei voice string sharing changed')
  at=locations.pop()
  if S.string_at(data,at)!=V.encode(was[sid],b['mapping']):raise ValueError('Parent Rei voice string differs')
  strings[at]=V.encode(new[sid],b['mapping']);audit.append(dict(id=sid,block=mid,line_references=indices,before=was[sid],after=new[sid],encoded_hex=strings[at].hex()))
 out,newtab,_=S.rebuild(data,tab,strings);final=S.patch_table(elf,tab,newtab);errors=SC.verify(elf,final,data,out,strings)
 if errors:raise ValueError('Rei voice readback failed: '+str(errors))
 return final,out,dict(strings=audit,blocks_verified=len(blocks),cue_and_rule_arrays_preserved=True,readback_errors=errors)

def plan():
 b=json.loads((BASE/'build.json').read_text('utf8'));seal=json.loads((ROOT/'work/ui/local_release_0.5.57.json').read_text('utf8'))
 if sha256_file(P.PROOF)!=seal['final_readback_sha256']or json.loads(P.PROOF.read_text('utf8'))['build_sha256']!=sha256_file(BASE/'build.json'):raise ValueError('Sealed parent metadata changed')
 for name,digest in b['outputs'].items():
  if sha256_file(BASE/name)!=digest:raise ValueError('Parent changed: '+name)
 oldterms=T.previous('work/glossary/library_terms.json')['terms'];newterms=json.loads(LT.GLOSSARY.read_text('utf8'))['terms']
 elf,hook=executable((BASE/'EBOOT.BIN').read_bytes(),b);rp,ri=rpw(b);stage_members,si=stage(b,LT.Resolver(oldterms),LT.Resolver(newterms));lib,li=libraries(b,oldterms,newterms)
 elf,srvc,vi=voice(elf,b,LT.Resolver(oldterms),LT.Resolver(newterms))
 entry=DB.translations()[T.CAPTION];expanded=L.expand(entry['en'],LT.Resolver(newterms));lines,index=C.caption(expanded);span=max(sum(map(C.W.advance,line))for line in lines[index:]);raw=bytes.fromhex(b['mapping'][C.CAPTION_MARK])+L.encode('\n'.join(lines[index:]),b['mapping'])
 native=C.origin_cases(elf,b['mapping'],{},only_rows=[(T.CAPTION,raw,span,False)],quads=(28,32))
 if min(c['left']for c in native)<270:raise ValueError('Location caption crosses the portrait')
 raw=EF.source_members(EF._settings(),[TS.MEMBER],{TS.MEMBER:TS.SOURCE_SHA})[TS.MEMBER];title,pix,_,info=TS.render(raw,VERSION);TS.verify(raw,title,pix)
 return dict(parent=b,elf=elf,rpw=rp,srvc=srvc,stage=stage_members,libraries=lib,title=title,title_info=info,report=dict(version=VERSION,parent_version='0.5.57',hook=hook,rpw=ri,stage=si,library=li,voice=vi,caption_native=native,caption_lines=lines,
  source_review=json.loads(T.DEST.read_text('utf8')),fonts_and_advances_unchanged=True,runtime_verified=False))

def build(p):
 if OUTPUT.exists():raise ValueError('Preserve candidate')
 OUTPUT.mkdir(parents=True);b=copy.deepcopy(p['parent']);audits={}
 for name in b['outputs']:
  if name not in CHANGED:shutil.copyfile(BASE/name,OUTPUT/name)
 for name in('font_1.bin','font_3.bin'):shutil.copyfile(BASE/name,OUTPUT/name)
 (OUTPUT/'EBOOT.BIN').write_bytes(p['elf']);(OUTPUT/'rpw.bin').write_bytes(p['rpw'])
 (OUTPUT/'SRVC.BIN').write_bytes(p['srvc'])
 archives={'RPW_DATA.CPK':{0:p['rpw']},'EFFPS3.CPK':{TS.MEMBER:p['title']},'STGZ3OF2.cpk':p['stage'],**p['libraries']}
 for name,replacements in archives.items():
  if not replacements:shutil.copyfile(BASE/name,OUTPUT/name);continue
  with CPK(BASE/name)as arc:compressed={r['id']for r in arc.files if r['id']in replacements and r['size']!=r['extract']}
  cpk_build(BASE/name,OUTPUT/name,replacements,compress=compressed);audits[name]=compare(BASE/name,OUTPUT/name,replacements)
 npdata=json.loads((ROOT/'config/tengoku.json').read_text('utf8'))['offline_sdat_tool'];cpk=OUTPUT/'STGZ3OF2.cpk';sdat=OUTPUT/'STGZ3OF2.SDAT';back=OUTPUT/'stage-roundtrip.cpk'
 subprocess.run([npdata,'-e',str(cpk),str(sdat)]+DB.NPDATA_ENCRYPT,check=True,capture_output=True);subprocess.run([npdata,'-d',str(sdat),str(back),'0'],check=True,capture_output=True)
 if sha256_file(cpk)!=sha256_file(back):raise ValueError('Stage decrypt roundtrip differs')
 back.unlink();b.update(version=VERSION,title_screen=p['title_info'],review58=p['report'],runtime_verified=False,layout_verified=False)
 b['executable']['output_sha256']=sha256(p['elf'])
 for key in('entries','used_bytes','ext_size','headroom_bytes'):b['executable']['ui_hook']['table'][key]=p['report']['hook'][key]
 for name in b['outputs']:b['outputs'][name]=sha256_file(OUTPUT/name)
 b['incremental_build']=dict(parent_version='0.5.57',parent_build_sha256=sha256_file(BASE/'build.json'),archive_isolation=audits,sdat_roundtrip=True)
 write_json(OUTPUT/'build.json',b);write_json(PROOF,dict(p['report'],build_sha256=sha256_file(OUTPUT/'build.json'),archive_isolation=audits,outputs=b['outputs']))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan();r=p['report']
 print('Native lookups',len(r['hook']['cases']),'Rei RPW fields',len(r['rpw']['cells']),'Stage records',len(r['stage']['changed_records']),'Library records',r['library']['changed_members']);print('Caption native cases:',r['caption_native'])
 if a.apply:build(p);print('Built',VERSION,'without installation or publication.')
 else:print('DRY RUN: no build written.')
if __name__=='__main__':main()
