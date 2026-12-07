"""Run the actual caption constructor, then the relocated drawer lookup."""
import struct
from tools import cfw_voice_diagnostic_check as C,library_build as L,voice_build as V,ui_hook as H

class Constructor:
 def __init__(self,elf):
  self.h=C.Harness(elf,{})
  self.shared=self.h.toc(-0x6028);self.initial=self.h.mem.read(self.shared,0x40)
  self.h.put(self.h.toc(-0x6018),C.ENGINE)
  self.h.mem.write(C.ENGINE+0x21c,struct.pack('>H',100))
  self.h.put(self.h.toc(-0x6014)+0x88,C.STRINGS)
  self.h.mem.write(C.STRINGS,b'Riddhe\0')
 def run(self,quote,channel=0,flag=0,speaker=None):
  h=self.h;h.mem.write(self.shared,self.initial);h.prepare(flag=flag,cue=7,version=3,lines=214,cached=False,channel=channel)
  h.mem.write(C.STRINGS+0x100,quote+b'\0')
  if speaker is not None:
   if not 0<=speaker<8:raise ValueError('Fixture speaker outside its eight prepared slots')
   h.mem.write(C.CTX+0x80+channel*0xec+0xc8,bytes([speaker]))
   h.put(h.toc(-0x6014)+0x88+4*speaker,C.STRINGS)
  for slot in range(4):h.put(C.CTX+slot*32+0x1c,C.STRINGS+0x100)
  h.mem.write(C.CTX+0x1040,b'CAPTION-CANARY!!')
  calls=[]
  def done(m,value=0):m.r[3],m.pc=value,m.lr
  def copy(m):
   dest=m.r[3];h.mem.write(dest,h.string(m.r[4])+b'\0');done(m,dest)
  def copy_n(m):
   dest=m.r[3];raw=h.string(m.r[4])[:m.r[5]];h.mem.write(dest,raw+bytes(m.r[5]-len(raw)));done(m,dest)
  def find(m):
   a,b=h.string(m.r[3]),h.string(m.r[4]);at=a.find(b);done(m,m.r[3]+at if at>=0 else 0)
  def play(m):calls.append(m.r[4]);done(m)
  m=h.machine(0x12e4bc);m.r[3:7]=[C.CTX,channel,0,0]
  m.hooks={0x2a340:lambda m:done(m),0x2a978:play,0x68f88c:copy,0x68a504:find,0x68fca0:copy_n}
  m.run({C.STOP},limit=5000)
  return dict(caption=h.string(C.CTX+0xfb3),context=h.mem.read(C.CTX,0x2000),calls=calls,steps=m.steps,
   canary=h.mem.read(C.CTX+0x1040,16))

def verify(elf,build,rows):
 from tools import battle_caption as B
 ctor=Constructor(elf);short=ctor.run(V.encode('「Test quote.」',build['mapping']))
 hook=build['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes']);read=H._reader(elf,H._headers(elf)[2]);count=0
 for row in rows:
  result=ctor.run(row['key'])
  if result['caption']!=row['key']or result['calls']!=[7]or result['canary']!=b'CAPTION-CANARY!!':raise ValueError('Native caption copy changed voice or overran state')
  a,z=bytearray(short['context']),bytearray(result['context']);a[0xfb3:0x1039]=z[0xfb3:0x1039]
  if a!=z:raise ValueError('Native caption key changes state outside its caption field')
  ptr,_=runner.run(result['caption']+b'\0')
  if ptr is None or read(ptr,len(row['english'])+1)!=row['english']+b'\0':raise ValueError('Complete battle caption is not drawn')
  count+=1
 riddhe=next(r for r in rows if '279:283'in r['string_ids']);raw=V.encode(riddhe['text'],build['mapping']);old=ctor.run(raw)
 before=L.decode(old['caption'],build['mapping'])
 if not before.endswith('traito')or old['canary']==b'CAPTION-CANARY!!':raise ValueError('Reported native cutoff was not reproduced')
 channels=[]
 for channel in range(4):
  result=ctor.run(riddhe['key'],channel)
  if result['caption']!=riddhe['key']or result['calls']!=[7]or result['canary']!=b'CAPTION-CANARY!!':raise ValueError('Battle caption channel differs')
  channels.append(dict(channel=channel,steps=result['steps'],voice_calls=result['calls']))
 return dict(native_constructor_cases=count,channel_cases=channels,reported_cutoff_reproduced=before,
  restored_text=riddhe['text'].replace('\\n','\n'),caption_bytes_before=len(raw),native_key_bytes=len(riddhe['key']),
  all_full_draw_payloads_verified=True,audio_selection_and_adjacent_context_preserved=True)
