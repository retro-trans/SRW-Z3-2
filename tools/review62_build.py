"""Carry sealed 0.5.61 and translate all native emblem footer combinations."""
import argparse,copy,json,shutil
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review61_build as P,emblem_footer as T,relocated_text as R,ui_hook as H,title_screen as TS,eff_art as EF
from tools.cpk import CPK
from tools.cpkpatch import build as cpk_build
from tools.verify_archives import compare
VERSION='0.5.62';BASE=P.OUTPUT;OUTPUT=ROOT/'work/output/builds'/VERSION;PROOF=ROOT/f'work/ui/review62_verified_{VERSION}.json'
CHANGED={'EBOOT.BIN','EFFPS3.CPK'}

def plan():
 b=json.loads((BASE/'build.json').read_text('utf8'));seal=json.loads((ROOT/'work/ui/local_release_0.5.61.json').read_text('utf8'))
 if sha256_file(P.PROOF)!=seal['final_readback_sha256']or json.loads(P.PROOF.read_text('utf8'))['build_sha256']!=sha256_file(BASE/'build.json'):raise ValueError('Sealed parent changed')
 for name,digest in b['outputs'].items():
  if sha256_file(BASE/name)!=digest:raise ValueError('Parent output changed: '+name)
 entries=T.hook_entries(H.PREPARED.read_bytes(),b['mapping'])
 elf,hook=R.append((BASE/'EBOOT.BIN').read_bytes(),b['executable']['ui_hook']['table'],entries)
 checks=T.verify(elf,b)
 raw=EF.source_members(EF._settings(),[TS.MEMBER],{TS.MEMBER:TS.SOURCE_SHA})[TS.MEMBER];title,pix,_,info=TS.render(raw,VERSION);TS.verify(raw,title,pix)
 return dict(parent=b,elf=elf,title=title,title_info=info,report=dict(version=VERSION,parent_version='0.5.61',hook=hook,emblems=checks,
  scope='All five Combat Record emblem requirements/effects, obtained and unobtained, both drawer input encodings.',
  widths=[dict(emblem=r['name'],need=r['widths_at_28'][0],effect=r['widths_at_28'][1],available=r['available'])for r in T.rows()],
  reused_project_translations=True,footer_only_effect_synonyms=['kills replaces shooting down enemies','Power Parts retains the full item category'],
  gameplay_thresholds_and_ownership_preserved=True,fonts_and_advances_unchanged=True,runtime_verified=False))

def build(p):
 if OUTPUT.exists():raise ValueError('Preserve existing candidate')
 OUTPUT.mkdir(parents=True);b=copy.deepcopy(p['parent'])
 for name in b['outputs']:
  if name not in CHANGED:shutil.copyfile(BASE/name,OUTPUT/name)
 for name in('font_1.bin','font_3.bin','rpw.bin','STGZ3OF2.cpk'):shutil.copyfile(BASE/name,OUTPUT/name)
 (OUTPUT/'EBOOT.BIN').write_bytes(p['elf']);replacements={TS.MEMBER:p['title']}
 with CPK(BASE/'EFFPS3.CPK')as arc:compressed={r['id']for r in arc.files if r['id']in replacements and r['size']!=r['extract']}
 cpk_build(BASE/'EFFPS3.CPK',OUTPUT/'EFFPS3.CPK',replacements,compress=compressed)
 audit=compare(BASE/'EFFPS3.CPK',OUTPUT/'EFFPS3.CPK',replacements)
 b.update(version=VERSION,title_screen=p['title_info'],review62=p['report'],runtime_verified=False,layout_verified=False)
 b['executable']['output_sha256']=sha256(p['elf'])
 for key in('entries','used_bytes','ext_size','headroom_bytes'):b['executable']['ui_hook']['table'][key]=p['report']['hook'][key]
 for name in b['outputs']:b['outputs'][name]=sha256_file(OUTPUT/name)
 b['incremental_build']=dict(parent_version='0.5.61',parent_build_sha256=sha256_file(BASE/'build.json'),archive_isolation={'EFFPS3.CPK':audit},sdat_unchanged=True)
 write_json(OUTPUT/'build.json',b);write_json(PROOF,dict(p['report'],build_sha256=sha256_file(OUTPUT/'build.json'),outputs=b['outputs']))

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();p=plan()
 print(VERSION,'emblems:',p['report']['emblems']['emblems'],'native constructor/draw cases:',p['report']['emblems']['native_draw_cases'])
 for r in p['report']['widths']:print(r)
 if a.apply:build(p);print('Built and read back; no installation or publication.')
 else:print('DRY RUN: no build written.')
if __name__=='__main__':main()
