"""Reproduce the reported 0.5.51 speaker-state overwrite; check sealed 0.5.59.

The constructor and its enemy-to-display state handoff execute unmodified PPC.
Audio/C helpers and upstream actor slots are fixture boundaries. No rendering
engine or live RPCS3 session is simulated, so this cannot certify a live portrait.
"""
import argparse,json,struct,shutil
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import battle_caption_check as C,battle_caption as B,voice_build as V,eboot_text as E,library_build as L,srvc as S,ui_hook as H
SID='33:3753'
DEST=ROOT/'work/ui/battle_portrait_0.5.51_to_0.5.59.json'

def packaged(version):
 path=ROOT/'work/output/builds'/version;b=json.loads((path/'build.json').read_text('utf8'));elf=(path/'EBOOT.BIN').read_bytes();data=(path/'SRVC.BIN').read_bytes()
 for name in('EBOOT.BIN','SRVC.BIN'):
  if sha256_file(path/name)!=b['outputs'][name]:raise ValueError('Sealed build component changed')
 source,source_elf=S.load_prepared();bank,offset=map(int,SID.split(':'));original=S.parse(source,S.read_table(source_elf,len(source)))[bank]
 indices=[i for i,n in enumerate(original.offs)if n==offset];block=S.parse(data,S.read_table(elf,len(data)))[bank];values={S.string_at(data,block.pool+block.offs[i])for i in indices}
 if not indices or len(values)!=1:raise ValueError('Reported quote identity changed')
 return b,elf,values.pop(),indices

def handoff(ctor,context):
 # Native enemy speaker identity -> displayed caption record.
 h=ctor.h;base=0x20004000;state=0x20002000
 h.mem.write(base,context);m=h.machine(0x14884c);m.r[27]=base;m.r[26]=state;m.r[28]=m.r[9]=0x20000000
 m.run({0x14885c},limit=8)
 return h.word(state+19564)

def verify():
 text=V.expanded(V.translations(),E.resolver())[SID];cases=[];captions={};indices=None
 for version in('0.5.51','0.5.59'):
  build,elf,quote,indices=packaged(version);expected=V.encode(text,build['mapping'])if version=='0.5.51'else B.encode(text,build['mapping'])
  if quote!=expected:raise ValueError('Packaged quote is not the expected source/fixed form')
  ctor=C.Constructor(elf)
  for channel in range(4):
   for speaker in range(8):
    before=ctor.run(V.encode('「Short caption.」',build['mapping']),channel,speaker=speaker)
    result=ctor.run(quote,channel,speaker=speaker);selected=struct.unpack_from('>I',result['context'],0x103c)[0]
    displayed=handoff(ctor,result['context']);safe=version=='0.5.59'
    if result['calls']!=before['calls']or result['calls']!=[7]or selected!=displayed:raise ValueError('Native cue/handoff differs')
    if safe:
     if selected!=speaker or result['canary']!=b'CAPTION-CANARY!!':raise ValueError('Fixed quote changes selected speaker')
     a,z=bytearray(before['context']),bytearray(result['context']);a[0xfb3:0x1039]=z[0xfb3:0x1039]
     if a!=z:raise ValueError('Fixed quote changes state outside its caption')
     hook=build['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes']);ptr,_=runner.run(result['caption']+b'\0');read=H._reader(elf,H._headers(elf)[2]);raw=B.display_bytes(text,build['mapping'])
     if ptr is None or read(ptr,len(raw)+1)!=raw+b'\0':raise ValueError('Full fixed caption lookup differs')
    elif selected==speaker or result['canary']==b'CAPTION-CANARY!!':raise ValueError('Reported overwrite no longer reproduced')
    cases.append(dict(version=version,channel=channel,fixture_speaker=speaker,selected_identity=selected,display_handoff_identity=displayed,voice_calls=result['calls'],adjacent_canary_preserved=result['canary']==b'CAPTION-CANARY!!'))
  captions[version]=dict(packaged_bytes=len(quote),decoded_visible=L.decode(result['caption'],build['mapping'])if not safe else text.replace('\\n','\n'),eboot_sha256=sha256(elf),srvc_sha256=build['outputs']['SRVC.BIN'])
 if not captions['0.5.51']['decoded_visible'].endswith('... and'):raise ValueError('Screenshot cutoff was not reproduced')
 return dict(schema=1,date='2026-12-07',reported_version='0.5.51',reported_voice='Holy Advent',reported_previous_portrait='Hibiki',string_id=SID,original_line_references=indices,
  captions=captions,cases=cases,old_overwrite_cases=32,fixed_state_and_full_caption_cases=32,native_handoff_cases=64,
  source_field_offset='0x103c',handoff_load_va='0x14884c',handoff_store_va='0x148858',cause='Oversized mapped English overwrites the native speaker identity after the caption buffer. The audio cue is submitted before the overwrite.',
  fix='Already included in sealed 0.5.59 caption relocation; no new game build or release artifact required.',runtime_verified=False,
  limitations='Upstream fixture speaker slots and C/audio boundaries are modeled. Reproduces corrupt speaker-state handoff and exact text cutoff; actual old-portrait retention and corrected live portrait still require RPCS3 playback.')

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();r=verify()
 print('Quote',SID,'0.5.51 visible:',r['captions']['0.5.51']['decoded_visible']);print('Native cases:',r['old_overwrite_cases'],'old overwrites;',r['fixed_state_and_full_caption_cases'],'fixed speaker/full-caption cases; handoffs',r['native_handoff_cases'])
 if not a.apply:print('DRY RUN: no evidence or game files written.');return
 src=ROOT.__class__('C:/Users/Binh/AppData/Local/Temp/codex-clipboard-e6836567-6c6c-4fdc-8b85-0dbd26aa0fbc.png');dest=ROOT/'incoming/2026-12-07-battle-portrait/holy-advent-hibiki.png';dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists():
  if sha256_file(dest)!=sha256_file(src):raise ValueError('Screenshot collision')
 else:shutil.copyfile(src,dest)
 r['screenshot']=dict(path=dest.relative_to(ROOT).as_posix(),sha256=sha256_file(dest));write_json(DEST,r)
if __name__=='__main__':main()
