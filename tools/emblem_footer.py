"""Translate the native assembled Combat Record emblem footer as one string."""
import struct,json
from functools import lru_cache
from tools import ui_hook as H,eboot_text as E,library_build as L
from tools.common import ROOT,sha256
from tools.review19_layout import width

NEED=0xa2c788
EFFECT=0xa2c79c
BUILDER=0x31e200
NAMES=('Iron','Bronze','Silver','Gold','Platinum')
AVAILABLE=860
DEST=ROOT/'work/translation/en/ui/emblem_footer.json'

@lru_cache(None)
def rows():
 source=H.PREPARED.read_bytes();read=H._reader(source,H._headers(source)[2]);values=E.load()['strings'];res=E.resolver();result=[]
 catalog=json.loads(DEST.read_text('utf8'))
 if catalog['schema']!=1 or catalog['version']!='0.5.62' or [(r['index'],r['name'])for r in catalog['emblems']]!=list(enumerate(NAMES)):raise ValueError('Emblem translation inventory changed')
 for index,name in enumerate(NAMES):
  fields=[]
  for table in (NEED,EFFECT):
   pointer=struct.unpack('>I',read(table+index*4,4))[0];raw=read(pointer,512).split(b'\0')[0];jp=raw.decode('utf8')
   if jp not in values:raise ValueError('Untranslated native emblem field')
   en=E.unshow(L.expand(values[jp]['en'],res))
   fields.append(dict(pointer=pointer,jp=jp,en=en,source_sha256=sha256(raw)))
  if not fields[0]['en'].startswith(name+' Emblem:'):raise ValueError('Native emblem order changed')
  original_effect=fields[1]['en']
  # Context-specific wording fits each original single effect row.
  for field,kind in zip(fields,('need','effect')):
   row=catalog['emblems'][index][kind]
   if row['source_sha256']!=field['source_sha256']:raise ValueError('Native emblem translation binding changed')
   en=row['en']
   if not en or not en.isascii()or '\n'in en:raise ValueError('Emblem field must be complete single-line English')
   field['en']=en
  spans=[width(f['en'],28)for f in fields]
  if any(span>AVAILABLE for span in spans):raise ValueError('Emblem text exceeds footer')
  result.append(dict(index=index,name=name,need=fields[0],effect=fields[1],original_effect_english=original_effect,
   widths_at_28=spans,available=AVAILABLE,table_sha256=sha256(read(NEED+index*4,4)+read(EFFECT+index*4,4))))
 return result

def hook_entries(elf,mapping):
 out={}
 for row in rows():
  for owned in (False,True):
   jp=row['need']['jp']+('\n'+row['effect']['jp']if owned else'')
   en=row['need']['en']+('\n'+row['effect']['en']if owned else'')
   for mode in ('cp932','utf8'):
    key=jp.encode('cp932')if mode=='cp932'else H.utf8_key(jp.encode('utf8'),elf)
    entry=dict(id='emblem:'+row['name']+':'+str(owned)+':'+mode,key=key,english=E.encode(en,mapping))
    if key in out and out[key]['english']!=entry['english']:raise ValueError('Conflicting emblem display')
    out[key]=entry
 return list(out.values())

def native(elf,index,owned):
 from tools.review51_native import machine
 vm,string=machine(elf);context=0x42000000;vm.mem.map(context,bytes(4096));vm.mem.write(H.TOC-5240,context.to_bytes(4,'big'))
 def done(v,value):v.r[3],v.pc=value,v.lr
 def copy(v):
  dst=v.r[3];raw=string(v.r[4])
  if len(raw)>=4096-72:raise ValueError('Emblem fixture buffer overflow')
  vm.mem.write(dst,raw+b'\0');done(v,dst)
 vm.hooks[0x68f88c]=copy
 # Only the upstream obtained/not-obtained state is supplied by the fixture.
 vm.hooks[0x31e1a8]=lambda v:done(v,int(owned))
 vm.r[3]=index;vm.pc=BUILDER;vm.run({vm.lr},limit=5000)
 return string(vm.r[3]),vm.steps

def verify(elf,build):
 from tools import srvc as S
 original=H.PREPARED.read_bytes()
 for lo,size in ((BUILDER,0x100),(NEED,40)):
  if elf[S.va_to_offset(elf,lo,size):S.va_to_offset(elf,lo,size)+size]!=original[S.va_to_offset(original,lo,size):S.va_to_offset(original,lo,size)+size]:raise ValueError('Native emblem constructor/tables changed')
 read=H._reader(elf,H._headers(elf)[2]);hook=build['executable']['ui_hook'];runner=H._Runner(elf,int(hook['stub_va'],16),hook['stub_bytes']);cases=[]
 for row in rows():
  for owned in (False,True):
   raw,steps=native(elf,row['index'],owned);expected=row['need']['jp']+('\n'+row['effect']['jp']if owned else'')
   if raw.decode('utf8')!=expected:raise ValueError('Native assembled emblem text differs')
   en=row['need']['en']+('\n'+row['effect']['en']if owned else'');wanted=E.encode(en,build['mapping'])
   for mode in ('cp932','utf8'):
    key=expected.encode('cp932')if mode=='cp932'else H.utf8_key(raw,elf)
    ptr,lookup_steps=runner.run(key+b'\0')
    if ptr is None or read(ptr,len(wanted)+1)!=wanted+b'\0':raise ValueError('Native emblem footer is untranslated')
    cases.append(dict(index=row['index'],emblem=row['name'],owned=owned,mode=mode,english=en,constructor_steps=steps,lookup_steps=lookup_steps))
 for index in (5,65535):
  if native(elf,index,True)[0]:raise ValueError('Invalid emblem index no longer returns blank')
 return dict(cases=cases,native_draw_cases=len(cases),emblems=5,invalid_indices_preserved=2,
  original_constructor_and_tables_preserved=True,modeled_boundaries=['ownership state','libc string helpers'],live_ui_verified=False)
