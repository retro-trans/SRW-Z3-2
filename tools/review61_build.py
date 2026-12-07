"""Carry sealed public 0.5.60; repair the four reported UI panels only."""
import argparse,copy,json,shutil,struct
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review61_layout as T,review60_build as P,ui_hook as H,srvc as S,relocated_text as R
from tools import ui_layout_text as UI,ui_catalog as U,battle_layout as B,library_build as L,title_screen as TS,eff_art as EF
from tools.cpk import CPK
from tools.cpkpatch import build as cpk_build
from tools.verify_archives import compare
VERSION=T.VERSION;BASE=P.OUTPUT;OUTPUT=ROOT/'work/output/builds'/VERSION;PROOF=ROOT/f'work/ui/review61_verified_{VERSION}.json'
CHANGED={'EBOOT.BIN','AIDDATAPACK.CPK','EFFPS3.CPK'}

def plan():
 b=json.loads((BASE/'build.json').read_text('utf8'));seal=json.loads((ROOT/'work/ui/local_release_0.5.60.json').read_text('utf8'))
 if sha256_file(P.PROOF)!=seal['final_readback_sha256']or json.loads(P.PROOF.read_text('utf8'))['build_sha256']!=sha256_file(BASE/'build.json'):raise ValueError('Parent build seal changed')
 for name,digest in b['outputs'].items():
  if sha256_file(BASE/name)!=digest:raise ValueError('Parent output changed: '+name)
 entries=T.hook_entries(H.PREPARED.read_bytes(),b['mapping'])
 elf,hook=R.append((BASE/'EBOOT.BIN').read_bytes(),b['executable']['ui_hook']['table'],entries)
 with CPK(BASE/'AIDDATAPACK.CPK')as arc:old=arc.read(next(e for e in arc.files if e['id']==0))
 growth=len(old)-len(B.source());w={at:r for r in U.fssa_strings(old,decode=lambda raw:L.decode(raw,b['mapping']))for at in r['widget_offsets']};p=T.plan();edits=[]
 for row in p['edits']:
  e=dict(row);at=row['widget_offset']+growth;e.update(widget_offset=at,source_sha256=sha256(w[at]['raw']),source_widget_sha256=sha256(old[at:at+32]));edits.append(e)
 aid,ui=UI.fssa_patch(old,edits,b['mapping'],source_decode=lambda raw:L.decode(raw,b['mapping']))
 raw=EF.source_members(EF._settings(),[TS.MEMBER],{TS.MEMBER:TS.SOURCE_SHA})[TS.MEMBER];title,pix,_,info=TS.render(raw,VERSION);TS.verify(raw,title,pix)
 return dict(parent=b,elf=elf,aid=aid,title=title,title_info=info,report=dict(version=VERSION,parent_version='0.5.60',hook=hook,ui=ui,layout=p,fonts_and_advances_unchanged=True,runtime_verified=False))

def build(p):
 if OUTPUT.exists():raise ValueError('Preserve existing candidate')
 OUTPUT.mkdir(parents=True);b=copy.deepcopy(p['parent'])
 for name in b['outputs']:
  if name not in CHANGED:shutil.copyfile(BASE/name,OUTPUT/name)
 for name in ('font_1.bin','font_3.bin','rpw.bin','STGZ3OF2.cpk'):shutil.copyfile(BASE/name,OUTPUT/name)
 (OUTPUT/'EBOOT.BIN').write_bytes(p['elf']);audits={}
 for name,replacements in {'AIDDATAPACK.CPK':{0:p['aid']},'EFFPS3.CPK':{TS.MEMBER:p['title']}}.items():
  with CPK(BASE/name)as arc:compressed={r['id']for r in arc.files if r['id']in replacements and r['size']!=r['extract']}
  cpk_build(BASE/name,OUTPUT/name,replacements,compress=compressed);audits[name]=compare(BASE/name,OUTPUT/name,replacements)
 b.update(version=VERSION,title_screen=p['title_info'],review61=p['report'],runtime_verified=False,layout_verified=False)
 b['executable']['output_sha256']=sha256(p['elf'])
 for key in ('entries','used_bytes','ext_size','headroom_bytes'):b['executable']['ui_hook']['table'][key]=p['report']['hook'][key]
 for name in b['outputs']:b['outputs'][name]=sha256_file(OUTPUT/name)
 b['incremental_build']=dict(parent_version='0.5.60',parent_build_sha256=sha256_file(BASE/'build.json'),archive_isolation=audits,sdat_unchanged=True)
 write_json(OUTPUT/'build.json',b);write_json(PROOF,dict(p['report'],build_sha256=sha256_file(OUTPUT/'build.json'),archive_isolation=audits,outputs=b['outputs']))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan()
 print(VERSION,'bound widgets:',p['report']['ui']['widgets'],'exact separator keys:',len(p['report']['hook']['cases']))
 if a.apply:build(p);print('Built and read back; no installation or publication.')
 else:print('DRY RUN: no build written.')
if __name__=='__main__':main()
