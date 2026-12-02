"""Source-bound consumable footer lines, reward label and microwave timer."""
import json,struct
from tools.common import ROOT,sha256
from tools import battle_layout as B,ui_catalog as U,ui_hook as H,eboot_text as E,library_build as L,rpw_text as RP
from tools.review19_layout import width
VERSION='0.5.56'
PARTS=ROOT/'work/translation/en/ui/review56_parts.json'
FACTION_FULL='Galactic Alliance of Humankind'
FACTION_DISPLAY='Human Gal. Alliance'
GOLD='review56:gold'

def part_lines():
 data=json.loads(PARTS.read_text('utf8'));cells=U.description_cells(RP.load_rpw());out=[]
 for rid,row in data['strings'].items():
  sources=[]
  for occurrence in row['occurrences']:
   cell=cells[occurrence['id']]
   if sha256(cell['raw'])!=occurrence['cell_source_sha256']:raise ValueError('Part description cell changed')
   jp=cell['text'].split('\n')[occurrence['line_index']]
   if sha256(jp.encode('cp932'))!=row['source_sha256']or sha256(jp.encode('utf8'))[:20]!=rid:raise ValueError('Part line changed')
   sources.append(jp)
  if len(set(sources))!=1 or not row['reviewed']:raise ValueError('Unreviewed/ambiguous part line')
  # Use the project's conservative part-description panel budget. Preserve
  # source row boundaries and ordinary glyphs even in narrower consumers.
  if width(row['en'],28)>540:raise ValueError('Part line exceeds conservative panel budget')
  out.append(dict(id='review56:part:'+rid,key=sources[0].encode('cp932'),en=row['en'],occurrences=len(sources),width_at_28=width(row['en'],28),available=540))
 if len(out)!=34:raise ValueError('Consumable line coverage changed')
 return out

def hook_entries(original,mapping):
 rows=part_lines()
 # Both the original static label and already-encoded stage team names can
 # reach this drawer. Only an exact standalone name receives the abbreviation.
 for key,ident in (('人類銀河同盟'.encode('cp932'),'jp'),(E.encode(FACTION_FULL,mapping),'compiled')):
  rows.append(dict(id='review56:faction:'+ident,key=key,en=FACTION_DISPLAY))
 return [dict(id=r['id'],key=r['key'],english=E.encode(r['en'],mapping))for r in rows]

def runtime_plan(mapping):
 # This native base also supplies the fallback fullwidth zero at +0; the
 # gold constructor copies the prefix at +4 and appends live numeral strings.
 source=H.PREPARED.read_bytes();read=H._reader(source,H._headers(source)[2]);va=H.TOC-0xd2c
 if int.from_bytes(read(va,4),'big')!=0xa0b238 or read(0xa0b238,11)!=b'\x82\x4f\0\0'+ '金塊　'.encode('cp932')+b'\0':raise ValueError('Gold constructor source changed')
 raw=read(0xa0b238,4)+E.encode('Gold ',mapping)+b'\0'
 return dict(payloads=[(GOLD,raw)],pointers=[dict(id=GOLD,va=va,offset=va-0x10000,old=0xa0b238)],inline=[],
  report=dict(gold_amount_unchanged=True,original_fallback_zero_preserved=True,runtime_verified=False))

def layout():
 source=B.source();widgets={at:r for r in U.fssa_strings(source)for at in r['widget_offsets']};edits=[]
 targets=[(0x8f344,'In:',550),(0x8f364,'turns',691.5),(0x8f384,'',None)]
 targets += [(at,'turns',691.5)for at in(0x8f184,0x8f224,0xa4e64,0xa4f24)]
 for at,en,x in targets:
  row=widgets[at];e=dict(widget_offset=at,en=en,source_sha256=sha256(row['raw']),source_widget_sha256=sha256(source[at:at+32]),
   notes='Preserve the live turn counter and native row pitch; isolate prefix, number and suffix within the narrow panel.')
  if x is not None:e['x']=(x-640)/640
  if en=='turns':e['font_quad']=20
  edits.append(e)
 if widgets[0x8f344]['text']!='到達まで' or widgets[0x8f364]['text']!='ターン':raise ValueError('Microwave source changed')
 return dict(schema=1,version=VERSION,edits=edits,source_member_sha256=sha256(source),
  bounds=dict(prefix_left=550,prefix_right=550+width('In:',23),number_left=627.5,number_right_conservative=683.5,
   suffix_left=691.5,suffix_right=691.5+width('turns',20),panel_right=751.5,
   faction_left=155.5,faction_right=155.5+width(FACTION_DISPLAY,32),funds_left=495.5),runtime_verified=False)

def gold_cases(elf,mapping):
 from tools.review51_native import machine
 out=[]
 for value in (1,9,10,99,100,30000,9999999,99999999):
  vm,string=machine(elf);vm.r[31]=value;vm.pc=0x389398;vm.run({0x389424},limit=2000)
  actual=string(vm.r[29]);wanted=E.encode('Gold ',mapping)+str(value).translate(str.maketrans('0123456789','０１２３４５６７８９')).encode('cp932')
  if actual!=wanted:raise ValueError('Native gold reward amount/label differs')
  # The following native 64-byte team-name copy must remain large enough.
  if len(actual)>=64:raise ValueError('Gold reward exceeds native copy')
  out.append(dict(amount=value,bytes=len(actual),steps=vm.steps))
 return out
