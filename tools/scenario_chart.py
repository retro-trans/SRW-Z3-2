"""Compile every bounded Scenario Chart recap, preserving native record identity."""
import json,struct
from tools.common import ROOT,sha256
from tools import scenario_chart_source as S,library_build as L,eboot_text as E,ui_hook as H,srvc

DIRECTORY=ROOT/'work/translation/en/chart_summaries'
LINE_UNITS=992
QUAD=(30,34)
PITCH=36
MAX_LINES=12
PATCHES=((0x1b9d78,0x38800028,0x38800022),(0x1b9d80,0x38600024,0x3860001e),(0x1b9d8c,0x38600038,0x38600024))

def translations():
 rows={}
 for path in sorted(DIRECTORY.glob('chart_*.json')):
  doc=json.loads(path.read_text('utf8'))
  if set(rows)&set(doc['strings']):raise ValueError('Duplicate chart translation')
  rows.update(doc['strings'])
 source=S.source_records()
 if set(rows)!={r['id']for r in source}:raise ValueError('Incomplete chart translation coverage')
 for r in source:
  e=rows[r['id']]
  if e['source_sha256']!=r['source_sha256']or not e['en'].strip():raise ValueError('Changed/untranslated chart source: '+r['id'])
 return rows

def characters():
 resolver=E.resolver()
 return {c for e in translations().values()for c in L.expand(e['en'],resolver)if 32<=ord(c)<127}

def compiled(mapping,widths):
 resolver=E.resolver();entries=translations();measure=lambda c:widths.get(c,32);members={};audit=[]
 for r in S.source_records():
  english=L.expand(entries[r['id']]['en'],resolver)
  if any(ord(c)>127 for c in english):raise ValueError('Untranslated chart/token: '+r['id'])
  text=L.wrap(english,measure,LINE_UNITS);lines=text.split('\n')
  if len(lines)>MAX_LINES or any(sum(map(measure,line))>LINE_UNITS for line in lines):raise ValueError('Chart text exceeds panel: '+r['id'])
  raw=L.encode(text,mapping)
  if L.decode(raw,mapping)!=text or b'\0'in raw:raise ValueError('Chart codec readback differs')
  rows=members.setdefault(r['member_id'],[])
  rows.append((r,raw))
  audit.append(dict(id=r['id'],source_sha256=r['source_sha256'],english=english,text=text,encoded_sha256=sha256(raw),encoded_bytes=len(raw),lines=len(lines),max_line_units=max(sum(map(measure,l))for l in lines)))
 out={}
 for mid,rows in members.items():
  data=bytearray()
  for index,(r,raw)in enumerate(rows):
   size=(16+len(raw)+1+31)&~31;next_offset=len(data)+size if index+1<len(rows)else 0
   offset=len(data);data+=r['stage_key'].encode('ascii')+struct.pack('>III',0,next_offset,0xffffffff)+raw+b'\0'
   data+=bytes(-len(data)%32)
   audit_row=next(a for a in audit if a['id']==r['id']);audit_row.update(record_offset=offset,record_size=size,next_offset=next_offset)
  out[mid]=bytes(data)
 return out,audit

def native_patch(elf):
 out=bytearray(elf);changes=[]
 for va,old,new in PATCHES:
  off=srvc.va_to_offset(elf,va)
  if elf[off:off+4]!=struct.pack('>I',old):raise ValueError('Chart font call changed: '+hex(va))
  out[off:off+4]=struct.pack('>I',new);changes.append(dict(va=hex(va),before=hex(old),after=hex(new)))
 return bytes(out),dict(changes=changes,quad=list(QUAD),pitch=PITCH,line_units=LINE_UNITS,max_lines=MAX_LINES,
  left=192,top=224,right=192+LINE_UNITS*QUAD[0]/32,bottom=224+(MAX_LINES-1)*PITCH+QUAD[1],
  original_panel_right=1128,original_panel_bottom=656,scope='Only the Scenario Chart summary draw call; existing glyph shapes and advances preserved.')

def hook_entries(elf,mapping):
 # The native chart formatter draws these prologue prefixes separately from titles.
 return [dict(id='chart:prologue-prefix:'+str(n),key=H.utf8_key(('プロローグ第'+chr(0xff10+n)+'話').encode('utf8'),elf),english=E.encode('Prologue '+str(n),mapping))for n in(1,2)]

def plan(settings,mapping,widths):
 members,rows=compiled(mapping,widths)
 return dict(members=members,rows=rows,report=dict(records=len(rows),chapters={'jigoku':108,'tengoku':112},line_units=LINE_UNITS,quad=list(QUAD),pitch=PITCH))

def verify_archive(path,p):
 from tools.cpk import CPK
 with CPK(path)as arc:
  for mid,raw in p['members'].items():
   if arc.read(next(e for e in arc.files if e['id']==mid))!=raw:raise ValueError('Packaged chart table differs')
 return len(p['rows'])
