"""Prepare sealed Automatic delivery for the complete emblem-footer update."""
import argparse,json,re,subprocess,shutil
from tools.common import ROOT,sha256_file,write_json
from tools import review62_build as B,release_prepare60 as P
VERSION=B.VERSION;FOLDER=ROOT/'work/output/releases'/VERSION
IMAGE=ROOT/f'work/output/iso/{VERSION}/Tengoku-hen-English-{VERSION}.iso'
READY=ROOT/f'work/ui/local_release_{VERSION}.json';CACHE=ROOT/'work/ui/review62_cache_files.json'

def checked():
 from tools import emblem_footer
 r=json.loads(B.PROOF.read_text('utf8'));i=json.loads(IMAGE.with_suffix('.json').read_text('utf8'))
 if r['emblem_catalog_sha256']!=sha256_file(emblem_footer.DEST):raise ValueError('Contextual translations changed after readback')
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json')or i['version']!=VERSION or i['files_verified_each_tree']!=82:raise ValueError('Incomplete build/image proof')
 if (r['fresh_source_widget_comparisons'],r['inherited_lookup_cases'],r['inherited_heading_cases'],r['emblems']['native_draw_cases'])!=(4803,47,750,20):raise ValueError('Readback incomplete')
 if len(r.get('screenshots',[]))!=2 or not r.get('preview'):raise ValueError('Screenshot evidence missing')
 p=ROOT/'work/output/scratch/screenshot-0.5.62-tests.log';raw=p.read_bytes();text=raw.decode('utf-16'if raw[:2]in(b'\xff\xfe',b'\xfe\xff')else'utf-8-sig');m=re.search(r'Ran (\d+) tests[^\r\n]*\r?\n\s*OK',text)
 if not m or int(m[1])<25:raise ValueError('Focused tests missing')
 return r,i,dict(passed=int(m[1]),log_sha256=sha256_file(p))

def cache():
 from tools import ui_hook as H
 data=json.loads((ROOT/'work/ui/review61_cache_files.json').read_text('utf8'));b=json.loads((B.OUTPUT/'build.json').read_text('utf8'))
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();source=H.PREPARED.read_bytes();read=H._reader(elf,H._headers(elf)[2]);before=H._reader(source,H._headers(source)[2])
 for row in data['files']:
  va=int(row['native_record_va'],16)
  if read(va,16)!=before(va,16):raise ValueError('Native install mapping changed')
  name,component=row['archive'],row['installed_component'];row.update(disc_bytes=(B.OUTPUT/name).stat().st_size,disc_sha256=b['outputs'][name],bytes=(B.OUTPUT/component).stat().st_size,sha256=sha256_file(B.OUTPUT/component))
 data.update(version=VERSION,scope='Nine read-only native installed-file identities; no installed data modified.')
 return data

def config():
 checked();old=json.loads((ROOT/'work/output/releases/0.5.60/automatic/artifacts/BUILD-MANIFEST.json').read_text('utf8'))
 out={k:old[k]for k in('game_id','game_name','platform','package_ids')};out.update(version=VERSION,source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),patches=[])
 source=next(p for p in old['patches']if p['source_version']=='original')
 sources=[('original',ROOT.__class__('E:/SRWZ3/iso/Dai-3-Ji Super Robot Taisen Z - Tengoku-hen (Japan).iso'),source['source_bytes']),('0.5.60',P.IMAGE,source['target_bytes'])]
 for version,path,size in sources:
  if path.stat().st_size!=size:raise ValueError('Source image size changed')
  out['patches'].append(dict(patch=f'SRW-Z3-2-PS3-English-{VERSION}-from-{version}.xdelta',edition='jp-bljs10299',language='en',source_version=version,source_format='iso',target_format='iso',source=str(path),target=str(IMAGE)))
 return out

def extras(apply=False):
 from tools.release_automatic60 import MIRRORS
 source=ROOT/'work/output/releases/0.5.60/automatic/artifacts';dest=FOLDER/'artifacts';files=[]
 for old,(name,digest)in MIRRORS.items():
  if sha256_file(source/name)!=digest:raise ValueError('Published Vita file changed')
  if(dest/name).exists():raise ValueError('Preserve existing Vita mirror')
  files.append(name)
 print('Unchanged Vita 0.1.4 files:',files)
 if not apply:print('DRY RUN: no mirrors or checksums written.');return
 for name in files:shutil.copyfile(source/name,dest/name)
 (dest/'SHA256SUMS.txt').write_text(''.join(sha256_file(p)+'  '+p.name+'\n'for p in sorted(dest.iterdir())if p.name!='SHA256SUMS.txt'),encoding='utf8')

def seal():
 from retro_trans.release import validate_directory
 from retro_trans.game_library import validate_registration
 import retro_trans
 r,i,tests=checked();manifest=validate_directory(FOLDER/'artifacts');validate_registration(manifest,'retro-trans/SRW-Z3-2')
 old=json.loads((ROOT/'work/output/releases/0.5.60/automatic/artifacts/BUILD-MANIFEST.json').read_text('utf8'));orig=next(p for p in old['patches']if p['source_version']=='original')
 expected={'original':(orig['source_sha256'],orig['source_bytes']),'0.5.60':(orig['target_sha256'],orig['target_bytes'])}
 if {p['source_version']for p in manifest['patches']}!=set(expected):raise ValueError('Unexpected delivery route')
 for p in manifest['patches']:
  if(p['source_sha256'],p['source_bytes'])!=expected[p['source_version']]or(p['target_sha256'],p['target_bytes'])!=(i['sha256'],i['bytes']):raise ValueError('Patch identity changed')
 if json.loads(CACHE.read_text('utf8'))!=cache():raise ValueError('Installed-file evidence changed')
 return dict(schema=1,version=VERSION,publication='pending_explicit_user_consent',github_release_created=False,runtime_verified=False,platform='PS3/RPCS3',source_commit=manifest['source_commit'],iso=i,manifest=manifest,validation=json.loads((FOLDER/'artifacts/VALIDATION.json').read_text('utf8')),final_readback_sha256=sha256_file(B.PROOF),focused_tests=tests,cache_map_sha256=sha256_file(CACHE),release_tool_version=retro_trans.__version__,release_tool_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT.__class__(retro_trans.__file__).parents[1],text=True).strip(),assets=[dict(name=p.name,bytes=p.stat().st_size,sha256=sha256_file(p))for p in sorted((FOLDER/'artifacts').iterdir())])

def main():
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=('cache','config','extras','seal'));ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 if a.action=='extras':extras(a.apply);return
 data=globals()[a.action]();print(VERSION,a.action,'verified; no installation or publication.')
 if not a.apply:print('DRY RUN: no metadata written.');return
 path=CACHE if a.action=='cache'else FOLDER/'release-local.json'if a.action=='config'else READY
 if path.exists():raise ValueError('Preserve existing delivery metadata')
 write_json(path,data)
if __name__=='__main__':main()
