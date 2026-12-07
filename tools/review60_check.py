"""Native heading coverage and exact screenshot caption/identity regressions."""
import struct
from tools import ui_hook as H,stage_heading as SH,battle_caption as B,battle_caption_check as C,cfw_voice_diagnostic_check as D,voice_build as V,eboot_text as E,library_build as L
from tools.common import ROOT,sha256
_lookup_state=None

def lookup(elf,build,key):
 global _lookup_state
 if _lookup_state is None or _lookup_state[0]is not elf:
  hook=build['executable']['ui_hook'];phs=H._headers(elf)[2];_lookup_state=(elf,H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes']),phs,H._reader(elf,phs))
 _,runner,phs,read=_lookup_state;ptr,steps=runner.run(key+b'\0')
 if ptr is None or not any(s[0]==1 and s[3]<=ptr<s[3]+s[5]for s in phs):return None,steps
 raw=bytearray()
 while read(ptr+len(raw),1)!=b'\0':
  raw+=read(ptr+len(raw),1)
  if len(raw)>8192:raise ValueError('Unbounded lookup text')
 return L.decode(bytes(raw),build['mapping']),steps

def headings(elf,build):
 rows=SH.native(elf);cases=[]
 for row in rows:
  key=row['raw']if row['mode']else H.utf8_key(row['raw'],elf);want=SH.english(row)
  actual,steps=lookup(elf,build,key)
  if actual!=want or any(ord(c)>127 for c in actual):raise ValueError('Assembled heading not translated: '+row['stage'])
  span=sum(build['widths'].get(c,32)for c in actual)
  if span>936:raise ValueError('Heading exceeds conservative single-row panel')
  cases.append(dict(index=row['index'],stage=row['stage'],kind=row['kind'],mode=row['mode'],key_hex=key.hex(),source_sha256=sha256(row['raw']),english=actual,line_units=span,native_formatter_steps=row['steps'],lookup_steps=steps))
 return dict(native_stage_records=375,native_encoding_cases=len(cases),unique_keys=len({r['key_hex']for r in cases}),max_line_units=max(r['line_units']for r in cases),cases=cases)

def captions(elf,build):
 from tools.battle_portrait_check import handoff
 texts=V.expanded(V.translations(),E.resolver());cases=[]
 old=(ROOT/'work/output/builds/0.5.51/EBOOT.BIN').read_bytes()
 for sid,jp,label in(('128:6282','モニカ','Monica'),('177:5543','ドクトリン','Doctrine')):
  text=texts[sid]
  for version,executable,quote in(('0.5.51',old,V.encode(text,build['mapping'])),('0.5.60',elf,B.encode(text,build['mapping']))):
   ctor=C.Constructor(executable);ctor.h.mem.write(D.STRINGS,jp.encode('utf8')+b'\0')
   for channel in range(4):
    for speaker in range(8):
     base=ctor.run(V.encode('「Short.」',build['mapping']),channel,speaker=speaker);r=ctor.run(quote,channel,speaker=speaker)
     name=r['context'][0xf94:0xfb3].split(b'\0')[0];flag=r['context'][0x1039];actor=struct.unpack_from('>I',r['context'],0x103c)[0];display=handoff(ctor,r['context'])
     if name!=jp.encode('utf8')or r['calls']!=[7]or actor!=display:raise ValueError('Speaker name bytes/audio/handoff changed')
     key=name if flag else H.utf8_key(name,executable);drawn,_=lookup(executable,build,key)
     if version=='0.5.60':
      if flag!=0 or actor!=speaker or drawn!=label:raise ValueError('Fixed speaker name/identity does not resolve')
      a,z=bytearray(base['context']),bytearray(r['context']);a[0xfb3:0x1039]=z[0xfb3:0x1039]
      if a!=z:raise ValueError('Fixed caption changes adjacent state')
      full,_=lookup(executable,build,r['caption'])
      if full!=text.replace('\\n','\n'):raise ValueError('Fixed complete caption does not resolve')
     elif flag==0 or drawn==label:raise ValueError('Old name-mode corruption was not reproduced')
     cases.append(dict(id=sid,version=version,channel=channel,fixture_speaker=speaker,name_encoding_flag=flag,name_lookup=drawn,actor_identity=actor,display_identity=display,voice_calls=r['calls']))
 return dict(cases=cases,old_cases=64,fixed_cases=64,monica_name_english='Monica',doctrine_label_correct=True,
  name_and_identity_native_state_verified=True,live_portrait_rendering_verified=False)
