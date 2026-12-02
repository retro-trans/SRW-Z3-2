"""Dry-run the chart's researched names after the independent meaning review."""
import argparse,json,re
from tools.common import ROOT,write_json
from tools import library_text as LT,scenario_chart as C
TERMS=(
 ('コロニー・アリエル','Colony Ariel','proposed','Original chart:4:0013; named Side 4 colony. Direct transliteration; corroborated at https://kikigamesommelier.blog.fc2.com/blog-entry-55.html .'),
 ('Ｘ－１８９９９','X-18999','confirmed','Original chart:4:0015/0016 exact designation; https://srw.wiki.cre.jp/wiki/L3_X18999_コロニー .'),
 ('アクエリア','Aquaria','confirmed','Aquarion mass-production machines, distinct from Aquaria City; https://mmecha.fandom.com/wiki/Mecha_and_Monsters_from_Aquarion .'),
 ('フィフス・ルナ','Fifth Luna','confirmed','Named asteroid; https://gundam.fandom.com/wiki/Fifth_Luna .'),
 ('ヤシマ作戦','Operation Yashima','confirmed','Existing project Library rt_259.json (sixth Angel), and original chart:4:0031.'),
 ('人類殲滅システム','Human Extermination System','confirmed','Existing project Library pt_341.json Simon/Viral/Rossiu; https://en.wikipedia.org/wiki/List_of_Gurren_Lagann_characters .'),
 ('多次元迷宮','Multiverse Labyrinth','confirmed','Original chart:4:0099 uses this variant for Anti-Spiral named technique; canon https://gurrenlagann.fandom.com/wiki/Multiverse_Labyrinth explicitly distinguishes the frequent multidimensional rendering.'),
 ('多元宇宙迷宮','Multiverse Labyrinth','confirmed','Canonical Japanese technique name alias; https://gurrenlagann.fandom.com/wiki/Multiverse_Labyrinth .'),
 ('学園都市防衛隊','Academy Defense Force','confirmed','Existing project English stage title for this label, reused in chart:4:0004; school defense group, not a new expanded faction identity.'),
)

def plan():
 glossary=json.loads(LT.GLOSSARY.read_text('utf8'));terms=glossary['terms'];outputs={};changes=[]
 for jp,en,status,source in TERMS:
  matches=[t for t in terms if t['jp']==jp]
  if matches:
   if any(t['en']!=en for t in matches):raise ValueError('Conflicting existing chart term')
  else:terms.append(dict(jp=jp,en=en,kind='keyword',status=status,source=source,targets=[],token=jp,profile=None))
 for path in sorted(C.DIRECTORY.glob('chart_*.json')):
  doc=json.loads(path.read_text('utf8'))
  if 'cross_review'not in doc:raise ValueError('Meaning review must precede name binding: '+path.name)
  for rid,row in doc['strings'].items():
   before=row['en']
   # Existing glossary tokens are opaque; bind only literal English spans.
   chunks=re.split(r'(\$\$.*?\$\$)',before)
   for index in range(0,len(chunks),2):
    for jp,en,_,_ in TERMS:chunks[index]=re.sub(r'(?<![A-Za-z])'+re.escape(en)+r'(?![A-Za-z])',lambda m:'$$'+jp+'$$',chunks[index])
   after=''.join(chunks)
   if after!=before:row['en']=after;changes.append(dict(id=rid,before=before,after=after))
  outputs[path]=doc
 outputs[LT.GLOSSARY]=glossary
 return outputs,dict(terms=len(TERMS),chart_rows_bound=len(changes),changes=changes)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();outputs,report=plan()
 print('Terms',report['terms'],'chart rows bound',report['chart_rows_bound'])
 for row in report['changes'][:3]:print(row)
 if a.apply:
  for path,doc in outputs.items():write_json(path,doc)
  write_json(ROOT/'work/ui/chart_term_bindings.json',report)
 else:print('DRY RUN: no glossary or translation changed.')
if __name__=='__main__':main()
