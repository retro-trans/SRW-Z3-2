"""Review five screenshot issues; dry-run source changes before applying."""
import argparse,copy,json,re,subprocess
from tools.common import ROOT,sha256,write_json
BASE_COMMIT='4e67b92'
VERSION='0.5.58'
CAPTION='206:t_1:3'
CHECKED_LINE='189:t_000:2'
DEST=ROOT/'work/ui/review58_source_changes.json'

def previous(path):
 return json.loads(subprocess.check_output(['git','show',BASE_COMMIT+':'+path],cwd=ROOT).decode('utf8'))

def source_changes():
 outputs={};audit=[]
 def load(path):
  p=ROOT/path;data=json.loads(p.read_text('utf8'));outputs[p]=data;return data
 ui=load('work/translation/en/ui/eboot.json')['strings']
 for jp,en in (('絶対守護領域','Absolute Defense System'),('サイコ・フレーム','Psycho-Frame')):
  old=ui[jp]['en'];ui[jp]['en']=en;ui[jp]['source']='user:2026-12-02'
  audit.append(dict(file='work/translation/en/ui/eboot.json',key=jp,before=old,after=en))
 terms=load('work/glossary/library_terms.json')['terms']
 for t in terms:
  if t['jp']=='サイコ・フレーム':
   t.update(en='Psycho-Frame',status='user',source='User spelling correction 2026-12-02: Psycho-Frame; preserve the distinct established term Psyco Waves.')
 if not any(t['jp']=='絶対守護領域'for t in terms):
  terms.append(dict(jp='絶対守護領域',kind='keyword',en='Absolute Defense System',status='user',source='User ability-name correction 2026-12-02.',targets=[],token='絶対守護領域',profile=None))
 def normalize(value):
  count=0
  if isinstance(value,dict):
   for k,v in value.items():
    if k in('en','DSCR','DSC2')and isinstance(v,str):
     value[k],n=re.subn(r'\bpsycoframe\b','Psycho-Frame',v,flags=re.I);count+=n
    elif isinstance(v,(dict,list)):count+=normalize(v)
  elif isinstance(value,list):
   for v in value:count+=normalize(v)
  return count
 for folder in ('library','dialogue'):
  for p in sorted((ROOT/'work/translation/en'/folder).glob('*.json')):
   data=json.loads(p.read_text('utf8'));n=normalize(data)
   if n:outputs[p]=data;audit.append(dict(file=p.relative_to(ROOT).as_posix(),psycho_frame_corrections=n))
 data=load('work/translation/en/dialogue/dlg_2030_00.json');r=data['rows'][CAPTION]
 if r['sha']!='a354418e14':raise ValueError('Location heading identity changed')
 old=r['en'];r['en']='　\n～$$メリダ島$$\n$$ミスリル$$ $$西太平洋戦隊$$ HQ / Office～'
 audit.append(dict(id=CAPTION,before=old,after=r['en']))
 # Unqualified Rei edits were already authored in the workspace. Verify and
 # include them in this build; retain explicitly qualified full/given fields.
 if ui['アヤナミレイ']['en']!='Rei Ayanami':raise ValueError('Unqualified Rei speaker is not canonical')
 names=json.loads((ROOT/'work/translation/en/ui/rpw_names.json').read_text('utf8'))
 if names['slots']['pilot-nw:831:0']['en']!='Rei Ayanami':raise ValueError('Rei display correction missing')
 qualified=[t for t in terms if t['jp']=='アヤナミレイ（仮称）']
 if len(qualified)!=1 or qualified[0]['en']!='Rei Ayanami (Tentative Name)':raise ValueError('Qualified Rei distinction changed')
 return outputs,dict(schema=1,version=VERSION,baseline_commit=BASE_COMMIT,changes=audit,
  clouseau=dict(id=CHECKED_LINE,source_sha='a1e84d7589',rows_examined=80,rows_in_slice=80,decision='Accurate: keep the source descriptive fragments and generic experiencer; no correction.'),
  heading=dict(id=CAPTION,source_sha='a354418e14',rows_examined=80,rows_in_slice=80,decision='Two portrait-safe lines; HQ preserves headquarters, with place, faction, full Fleet name and Office retained.'),
  rei=dict(unqualified='Rei Ayanami',qualified='Rei Ayanami (Tentative Name)',qualified_given='Rei (Tentative Name)'),psyco_waves_preserved=True)

def hook_entries(original,mapping):
 from tools import eboot_text as E
 out=[dict(id='review58:'+key,key=key.encode('cp932'),english=E.encode(en,mapping))for key,en in(
  ('絶対守護領域','Absolute Defense System'),('サイコ・フレーム','Psycho-Frame'),('アヤナミレイ','Rei Ayanami'))]
 from tools import mission_text as M,mission_display as MD
 rendered=M.plan(MD.advance);jp=next(k for k in rendered if 'アヤナミレイ'in k);ident='mission-display:'+sha256(jp.encode('cp932'))[:16]+':'
 out += [r for r in MD.hook_entries(original,rendered,mapping)if r['id'].startswith(ident)]
 # Name shortening must not change the stage's static mission-key row count.
 from tools.library_text import Resolver
 from tools import library_build as L
 res=Resolver(previous('work/glossary/library_terms.json')['terms']);row=next(r for r in MD.rows(rendered)if r['jp']==jp);prior=dict(row,raw_en=L.expand(M.load()['strings'][jp]['en'],res))
 if MD.stage_key(row)!=MD.stage_key(prior):raise ValueError('Rei mission needs a stage-key rebuild')
 return out

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();outputs,report=source_changes()
 for r in report['changes']:print(r)
 print('Rei:',report['rei'],'Clouseau: accurate, unchanged; two 80-row source reviews.')
 if not a.apply:print('DRY RUN: no source text written.');return
 for p,data in outputs.items():
  old=p.read_bytes();newline='\r\n'if b'\r\n'in old else'\n';indent=1 if b'\n "'in old else 2
  new=(json.dumps(data,ensure_ascii=False,indent=indent)+'\n').replace('\n',newline).encode('utf8')
  p.write_bytes(new)
 write_json(DEST,report)
if __name__=='__main__':main()
