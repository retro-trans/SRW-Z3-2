"""Fit replay, carry-over, editable names and sound options to native fields."""
import argparse,json,struct
from tools.common import ROOT,sha256,write_json
from tools import battle_layout as B,ui_catalog as U,menu_layout as M,ui_hook as H
from tools.review19_layout import width

VERSION='0.5.61'
DEST=ROOT/'work/translation/en/ui/review61_layout.json'
INTRO='Start a new game carrying over the funds, Z-Chips, PP and kills earned during this playthrough.'
UPGRADE='From the fourth playthrough onward, the mech and weapon upgrade limit rises to '
PARTS='For each completed playthrough, you may carry over 5 Power Parts owned at the end of the game (maximum 25; excludes Emblems).'
SHOTS=(('replay','699f7432-b2c9-4f83-8dc6-f50221c60951'),('carry','4e5feff7-1205-4300-861d-6b4f8eddf0e1'),('name','a6011136-75dc-47c4-a8ab-8d11c302beac'),('sound','cfaf24b0-8265-4d18-80aa-d738aee82a06'))

def wrap(text,limit,q):
 lines=['']
 for word in text.split():
  joined=(lines[-1]+' '+word).strip()
  if width(joined,q)>limit:lines.append(word)
  else:lines[-1]=joined
 if '\n'.join(lines).split()!=text.split() or any(width(x,q)>limit for x in lines):raise ValueError('Incomplete wrapped text')
 return '\n'.join(lines)

def plan():
 s=B.source();w={a:r for r in U.fssa_strings(s)for a in r['widget_offsets']};edits=[];bounds=[]
 def bind(at,en=None,x=None,y=None,q=None,pitch=None,blank=False,native=False):
  r=w[at];e=dict(widget_offset=at,source_sha256=sha256(r['raw']),source_widget_sha256=sha256(s[at:at+32]))
  if en is not None:e['en']=en
  if x is not None:e['x']=(x-640)/640
  if y is not None:e['y']=(y-360)/360
  if q is not None:e['font_quad']=q
  if pitch is not None:e['line_pitch']=pitch
  if blank:e['blank_bullet']=True
  if native:e['font_style']='native-label'
  edits.append(e)
 def bound(label,text,x,q,limit):
  right=x+width(text,q)
  if right>limit:raise ValueError('Field collision: '+label)
  bounds.append(dict(label=label,text=text,x=x,quad=q,right=right,limit=limit,gap=limit-right))
 # Preserve the two original UI variants and the independent colored subject.
 bind(0x99a64,'Replay Bonuses',q=19)
 bound('Replay heading','Replay Bonuses',602.5,19,758)
 head=wrap(INTRO,950,22)
 if head.count('\n')!=1:raise ValueError('Replay introduction needs two rows')
 bind(0x9a2a4,head+'\n'+UPGRADE,x=113.5,y=122,q=22,pitch=29)
 bind(0x9a1e4,UPGRADE,x=113.5,y=180,q=22)
 highlight=113.5+width(UPGRADE,22)
 for at in (0x9a204,0x9a2c4):bind(at,'15 levels.',x=highlight,y=180,q=22)
 bound('Upgrade statement',UPGRADE+'15 levels.',113.5,22,1165)
 labels='2nd Playthrough:\n3rd Playthrough:\n4th Onward:'
 for at in (0x9a224,0x9a304):bind(at,labels,x=386,q=26)
 for line in labels.split('\n'):bound('Replay rate label',line,386,26,623.5)
 body=wrap(PARTS,970,24)
 if body.count('\n')>2:raise ValueError('Part explanation exceeds panel')
 for at in (0x9a264,0x9a344):bind(at,body,x=155,y=471,q=24,pitch=29)
 # The original Japanese highlights duplicate fragments of the full English.
 for at in (0x9a284,0x9a364):bind(at,'')
 for line in body.split('\n'):bound('Part carry-over explanation',line,155,24,1135)
 # Both native percentages and live carry counts remain unchanged.
 bind(0x95c64,'Power Parts Carry Over',q=25)
 bound('Carry-over heading','Power Parts Carry Over',16.5,25,397)
 bind(0x95d04,'Selected:\nLimit:',q=23)
 bind(0x95cc4,'Owned',q=23)
 bind(0x95ce4,'Carry',x=535,q=23)
 for at in (0x95c24,0x95d44,0x9df44):bind(at,'Category',q=20)
 bound('Category legend','Category',708.5,20,815)
 # Shared native long-name list template; retain icons, rows and actual names.
 bind(0x8acc4,q=25)
 for name in ('Nyan-Nyan Sp. Tuna Bun','Inertial Control System','Hyperdim. Target Lock'):
  bound('List name',name,103.5,25,417)
 bind(0x91804,'Name\nNickname',x=345,q=24)
 bound('Editable name label','Nickname',345,24,467)
 # The one-character separator is also used by dynamic name draws.
 bind(0x89f24,' ')
 # Retain every settings row, including deliberately empty rows.
 blocks={
  0x94504:'\u3000Voice Vol.\n\u3000SE Vol.\n\u3000BGM Vol.\n\n\u3000BGM After Battle\n\n\u3000Battle BGM Priority',
  0x945a4:'\u3000Voice Vol.\n\u3000SE Vol.\n\u3000BGM Vol.\n\n\n\n\n\u3000Remember Sort/Info',
  0x94604:'\u3000Voice Vol.\n\u3000SE Vol.\n\u3000BGM Vol.\n\n\u3000BGM After Battle\n\n\u3000Battle BGM Priority\n\n\u3000Replace Built-in BGM',
  0x946a4:'\u3000Voice Vol.\n\u3000SE Vol.\n\u3000BGM Vol.\n\n\n\u3000Replace Built-in BGM\n\n\u3000Remember Sort/Info'}
 for at,en in blocks.items():
  if not w[at]['text'].startswith('・音声設定'):raise ValueError('Settings variant binding changed')
  bind(at,en,blank=True)
 for at in (0x94564,0x94664):bind(at,'\u3000Maximum Break BGM',blank=True)
 for at in (0x94584,0x94684):bind(at,'')
 for at,en in ((0x94a44,'\u3000Select Battle BGM'),(0x94a64,'\u3000Battle BGM Settings')):bind(at,en,blank=True)
 for at,en in ((0x949a4,'Special Theme'),(0x94904,'Squad'),(0x94a04,'Mech Theme')):bind(at,en,q=22)
 bind(0x94aa4,'User Theme',q=25)
 bound('Maximum Break setting','Maximum Break BGM',223.5,28,522)
 return dict(schema=1,version=VERSION,source_member_sha256=sha256(s),edits=edits,bounds=bounds,
  preserved=['percentages','part limits','owned quantities','name input cells','sound option values','help descriptions','font archives'],
  shared_list_name_template=hex(0x8acc4),runtime_verified=False)

def hook_entries(original,mapping):
 key='・'.encode('cp932');blank=M.encode(dict(en=' '),mapping)
 return [dict(id='review61:separator:'+kind,key=k,english=blank)for kind,k in [('cp932',key),('utf8',H.utf8_key('・'.encode('utf8'),original))]]

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan()
 print('Bound widgets:',len(p['edits']),'measured fields:',len(p['bounds']))
 for r in p['bounds']:print(r['label'],repr(r['text']),'right',round(r['right'],2),'limit',r['limit'])
 if a.apply:write_json(DEST,p)
 else:print('DRY RUN: no layout data written.')
if __name__=='__main__':main()
