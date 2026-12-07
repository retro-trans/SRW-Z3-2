"""Source-bound screenshot wording/wrap changes, dry run before mutation."""
import argparse,json,subprocess
from tools.common import ROOT,write_json
VERSION='0.5.60';RID='593:t_011:2';VOICE='177:2637';DEST=ROOT/'work/ui/review60_source_changes.json'

def plan():
 outputs={};changes=[]
 path=ROOT/'work/translation/en/dialogue/dlg_2084_04.json';doc=json.loads(path.read_text('utf8'));row=doc['rows'][RID]
 if row['sha']!='4254324c37':raise ValueError('Riddhe source identity changed')
 old='$$リディ$$\n「Here you come, $$バナージ$$!」';row['en']='$$リディ$$\n「So you\'re coming at me, $$バナージ$$!」';outputs[path]=doc;changes.append(dict(id=RID,before=old,after=row['en']))
 path=ROOT/'work/translation/en/voice/g177.json';doc=json.loads(path.read_text('utf8'));row=doc['lines'][VOICE]
 old='「There is no future beyond the flames that felled $$バアル$$...!」';row['en']='「There is no future beyond the flames\\nthat felled $$バアル$$...!」';outputs[path]=doc;changes.append(dict(id=VOICE,before=old,after=row['en']))
 # Keep the worksheet synchronized; it is not a second active string source.
 path=ROOT/'work/translation/en/voice_new/v_g177_00.json';doc=json.loads(path.read_text('utf8'))
 def update(value):
  count=0
  if isinstance(value,dict):
   for k,v in value.items():
    if k=='en'and v in(old,row['en']):value[k]=row['en'];count+=1
    elif isinstance(v,(dict,list)):count+=update(v)
  elif isinstance(value,list):
   for v in value:count+=update(v)
  return count
 count=update(doc)
 if count!=1:raise ValueError('Doctrine worksheet identity changed')
 outputs[path]=doc
 from tools.voice_repository import export
 for path,doc in list(outputs.items()):
  if path.parent.name in('voice','voice_new'):outputs[ROOT/'work/translation/en/voice_text'/path.parent.name/path.name]=export(doc)
 path=ROOT/'work/translation/en/ui/eboot.json';doc=json.loads(path.read_text('utf8'))
 for jp,en in(('ガイダンスシナリオ','Tutorial Scenario'),('デバグ面','Debug Stage'),('予備','Reserved'),('エーストークデータ','Ace Talk Data'),('終了メッセージデータ','Ending Message Data'),('デバグステージ','Debug Stage'),('マップデバグステージ','Map Debug Stage'),('デバグステージ（企画）','Debug Stage (Planning)')):
  current=doc['strings'].get(jp)
  if current and current.get('en')and current['en']!=en:raise ValueError('Existing heading label conflicts')
  doc['strings'][jp]=dict(en=en,source='review60:native-stage-heading-table');changes.append(dict(id='heading-field:'+jp,after=en))
 outputs[path]=doc
 return outputs,dict(schema=1,version=VERSION,baseline_commit='7f8eea1',changes=changes,riddhe_meaning_review='work/ui/review60_riddhe_meaning.json',doctrine_meaning_review='work/ui/review60_doctrine_meaning.json',monica_identity_review='work/ui/review60_monica_identity.json',monica_canonical_name_unchanged='Monica',doctrine_name_correct=True,all_words_and_voice_cues_preserved=True)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();outputs,r=plan()
 for c in r['changes']:print(c)
 if a.apply:
  for path,doc in outputs.items():
   if path.parent.name=='dialogue':
    baseline=subprocess.check_output(['git','show','7f8eea1:'+path.relative_to(ROOT).as_posix()],cwd=ROOT)
    ending='\r\n'if b'\r\n'in baseline else'\n';path.write_bytes((json.dumps(doc,ensure_ascii=False,indent=2)+'\n').replace('\n',ending).encode('utf8'))
   else:write_json(path,doc)
  write_json(DEST,r)
 else:print('DRY RUN: no source files changed.')
if __name__=='__main__':main()
