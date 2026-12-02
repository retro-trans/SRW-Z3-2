"""Source-bound Sub Order counters and compact Team Setup card captions."""
import argparse,struct
from tools.common import ROOT,sha256,write_json
from tools import battle_layout as B,ui_catalog as U,status_layout as S,native_labels as N,menu_layout as M
from tools.review19_layout import width
VERSION='0.5.57'
DEST=ROOT/'work/translation/en/ui/review57_layout.json'

def plan():
 s=B.source();widgets={at:r for r in U.fssa_strings(s)for at in r['widget_offsets']};edits=[]
 def bind(at,en=None,x=None,y=None,q=None,native=False):
  r=widgets[at];e=dict(widget_offset=at,source_sha256=sha256(r['raw']),source_widget_sha256=sha256(s[at:at+32]))
  if en is not None:e['en']=en
  if x is not None:e['x']=(x-640)/640
  if y is not None:e['y']=(y-360)/360
  if q is not None:e['font_quad']=q
  if native:e['font_style']='native-label'
  edits.append(e)
 bind(0x963c4,'Undeployed:\nSlots:',native=True)
 bind(0x963e4,'Left:',x=203.5,native=True)
 for at,a,b in ((0xa1ee4,'SKL','DEF'),(0xa1f04,'EVD','HIT')):
  bind(at,S.CELL[a]+'\n'+S.CELL[b])
 bind(0xa1f24,'Arm.\nMob.\nHit',x=626.5,y=364,q=17,native=True)
 bind(0xa1e64,'Upgrades',y=357.5,q=18,native=True)
 bind(0xa1864,q=25)
 bind(0xa1724,'MV',x=465.5,y=608.375,q=18,native=True)
 bind(0xa17e4,'MV',x=649.5,y=378,q=16,native=True)
 bind(0xa4be4,'MV\nMV',x=459.5,y=597.84375,q=21,native=True)
 at=0xb6488
 if struct.unpack_from('>ffHBB',s,at)[2:]!=(113,15,0):raise ValueError('Capacity counter binding changed')
 elements=[dict(element_offset=at,source_element_sha256=sha256(s[at:at+12]),x=(193.5-640)/640)]
 bounds=[]
 for name,text,left,q,limit in (
  ('Undeployed','Undeployed:',59.5,25,247.5),('Capacity','Slots:',59.5,25,151),
  ('Remaining','Left:',203.5,25,279.5),('Armor','Arm.',626.5,17,681.5),
  ('Mobility','Mob.',626.5,17,681.5),('Accuracy','Hit',626.5,17,681.5),
  ('Upgrade heading','Upgrades',692.5,18,802.5),('Single footer','MV',465.5,18,504.5),('Double footer','MV',459.5,21,504.5)):
  span=N.width(text,q);gap=limit-left-span
  if gap<8:raise ValueError('Caption collision: '+name)
  bounds.append(dict(name=name,text=text,left=left,quad=q,width=span,limit=limit,gap=gap))
 menu_width=width('Mech/Wpn Upg',25)
 if menu_width>192:raise ValueError('Upgrade command clips')
 return dict(schema=1,version=VERSION,source_member_sha256=sha256(s),edits=edits,element_edits=elements,bounds=bounds,
  mini_pilot=dict(labels=['SKL','DEF','EVD','HIT'],font_quads=[21],one_cell=True,colons_removed=True,larger_training_family_already_compact=True),
  menu=dict(text='Mech/Wpn Upg',quad=25,width=menu_width,available=200),
  meaning_review=dict(reviewed_widgets=6,adjacent_widgets=18,decision='Slots denotes total capacity; Left denotes remaining capacity. Arm./Mob./Hit retain stat meanings. Upgrades labels percentage/rank. One-cell pilot labels match CQB/RNG.'),
  fonts_changed=False,live_values_changed=False,runtime_verified=False)

def hook_entries(original,mapping):
 # Exact multiline card keys can also arrive as runtime text overrides. Keep
 # their output identical to the preloaded widgets; unrelated status keys stay.
 s=B.source();w={at:r for r in U.fssa_strings(s)for at in r['widget_offsets']};edits={r['widget_offset']:r for r in plan()['edits']}
 return [dict(id='review57:'+hex(at),key=w[at]['raw'],english=M.encode(edits[at],mapping))for at in(0xa1ee4,0xa1f04,0xa1f24,0xa1e64)]

def native_counters(elf):
 from tools import ppc_exec as P,ui_hook as H
 mem=P.Memory()
 for i,seg in enumerate(H._headers(elf)[2][:2]):mem.map(seg[3],elf[seg[2]:seg[2]+seg[5]],writable=i==1)
 mem.map(0x40000000,bytes(0x4000));mem.map(0x41000000,bytes(0x200));rows=[]
 s=B.source()
 for at,endpoint,limit,label_right in ((0xb647c,305,999,231.375),(0xb6488,193.5,99,142.3125),(0xb6494,327,99,271.46875)):
  style=struct.unpack_from('>H',s,at+8)[0];raw=s[0xae784+style*20:0xae784+(style+1)*20]
  pitch,quad=raw[12:14];offset=struct.unpack_from('>f',raw)[0]*640
  mem.write(0x41000068,struct.pack('>f',quad));mem.write(0x41000070,struct.pack('>f',pitch))
  for value in sorted({0,9,24,limit}):
   vm=P.Machine(mem);vm.r[1]=0x40003000;vm.r[2]=H.TOC;vm.r[28]=value;vm.pc=0x14f10
   vm.run({0x14ba0,0x14ba4},limit=1000)
   if vm.r[24]!=len(str(value)):raise ValueError('Native digit count changed')
   vm.r[27]=0x41000000;vm.f[31]=endpoint+offset;vm.pc=0x14f5c;vm.run({0x14bb4},limit=vm.steps+100)
   left=vm.f[31]-2;gap=left-label_right
   if gap<8:raise ValueError('Native Sub Order counter collision')
   rows.append(dict(element=hex(at),value=value,digits=vm.r[24],left=left,gap=gap,steps=vm.steps))
 return rows

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan()
 print('Widgets:',len(p['edits']),'Numeric endpoints:',len(p['element_edits']),'minimum caption gap:',min(r['gap']for r in p['bounds']))
 if a.apply:write_json(DEST,p)
 else:print('DRY RUN: no layout data written.')
if __name__=='__main__':main()
