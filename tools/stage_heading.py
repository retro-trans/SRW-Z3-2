"""Bind complete operation headings to every native stage-table record."""
import struct,re
from functools import lru_cache
from tools import ui_hook as H,cfw_voice_diagnostic_check as C,eboot_text as E,library_build as L
from tools.common import sha256
TABLE=0xa1f984

def native(elf):
 h=C.Harness(elf,{})
 # Unmodified static initializer fills CP932/UTF8 title pointers for all375 rows.
 m=h.machine(0x1db43c);m.run({0x1db3cc},limit=5000)
 def done(m,v=0):m.r[3],m.pc=v,m.lr
 def clear(m):h.mem.write(m.r[3],bytes([m.r[4]&255])*m.r[5]);done(m,m.r[3])
 def cat(m):
  p=m.r[3];h.mem.write(p+len(h.string(p)),h.string(m.r[4])+b'\0');done(m,p)
 def cat_n(m):
  p=m.r[3];h.mem.write(p+len(h.string(p)),h.string(m.r[4])[:m.r[5]]+b'\0');done(m,p)
 def copy_n(m):
  p=m.r[3];b=h.string(m.r[4])[:m.r[5]];h.mem.write(p,b+bytes(max(0,m.r[5]-len(b))));done(m,p)
 rows=[]
 for i in range(375):
  record=TABLE+i*52;raw=h.mem.read(record,52);name=h.string(h.word(record+4)).decode('ascii')
  def lookup(m):
   if m.r[3]==h.toc(-0x41c0):done(m,TABLE+((i+1)%375)*52);return
   if m.r[3]!=record and h.string(m.r[3])!=name.encode('ascii'):raise ValueError('Native stage lookup fixture changed: '+hex(m.r[3]))
   done(m,record)
  common={0x1dcd78:lookup,0x1db344:lambda m:done(m,1),0x69327c:clear,0x68f400:cat,0x68f978:cat_n,0x68fca0:copy_n,0x68a2ac:lambda m:done(m,len(h.string(m.r[3])))}
  for mode,codec in((1,'cp932'),(0,'utf8')):
   m=h.machine(0x1dd4f0);m.r[3:7]=[h.word(record+4),C.BUFFER,512,mode];m.hooks=common;m.run({C.STOP},limit=5000);prefix=h.string(C.BUFFER)
   m=h.machine(0x1dd8e4);m.r[3:8]=[h.word(record+4),C.BUFFER,512,mode,0];m.hooks=common;m.run({C.STOP},limit=8000);full=h.string(C.BUFFER)
   title=h.string(h.word(record+(16 if mode else 20)))
   rows.append(dict(index=i,stage=name,kind=raw[30],mode=mode,prefix=prefix.decode(codec),title=title.decode(codec),full=full.decode(codec),raw=full,steps=m.steps,record_sha256=sha256(raw)))
 return rows

@lru_cache(None)
def translations():return E.load()['strings'],E.resolver()

def english(row):
 values,res=translations()
 def translate(text):
  if not text:return ''
  if text in values and values[text].get('en'):return E.unshow(L.expand(values[text]['en'],res))
  n=re.fullmatch('第([０-９]+)話',text)
  if n:return 'Episode '+str(int(n[1]))
  n=re.fullmatch('プロローグ第([０-９]+)話',text)
  if n:return 'Prologue '+str(int(n[1]))
  if re.fullmatch(r'[A-Za-z0-9_ .-]+',text):return text
  raise ValueError('Untranslated heading field: '+repr(text))
 prefix,title=translate(row['prefix']),translate(row['title'])
 return prefix+(': 'if prefix and title else'')+title

def hook_entries(elf,mapping):
 out={}
 for row in native(elf):
  if not row['raw']:continue
  en=english(row);key=row['raw']if row['mode']else H.utf8_key(row['raw'],elf)
  entry=dict(id='stage-heading:'+str(row['index'])+':'+str(row['mode']),key=key,english=E.encode(en,mapping))
  if key in out and out[key]['english']!=entry['english']:raise ValueError('Conflicting assembled heading')
  out[key]=entry
 return list(out.values())
