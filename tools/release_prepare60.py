"""Seal the six-screenshot fixes for official Retro Trans public delivery."""
import argparse,copy,json,re,subprocess,sys
from tools.common import ROOT,sha256_file,write_json
from tools import review60_build as B,release_prepare55 as P,ui_hook as H
VERSION=B.VERSION;SDK=P.SDK;FOLDER=ROOT/'work/output/releases'/VERSION
IMAGE=ROOT/f'work/output/iso/{VERSION}/Tengoku-hen-English-{VERSION}.iso'
READY=ROOT/f'work/ui/local_release_{VERSION}.json';CACHE=ROOT/'work/ui/review60_cache_files.json'

def cache():
 data=copy.deepcopy(json.loads((ROOT/'work/ui/review59_cache_files.json').read_text('utf8')));b=json.loads((B.OUTPUT/'build.json').read_text('utf8'))
 elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();source=H.PREPARED.read_bytes();rd=H._reader(elf,H._headers(elf)[2]);original=H._reader(source,H._headers(source)[2])
 for row in data['files']:
  va=int(row['native_record_va'],16)
  if rd(va,16)!=original(va,16):raise ValueError('Native install mapping changed')
  name,component=row['archive'],row['installed_component']
  if sha256_file(B.OUTPUT/name)!=b['outputs'][name]:raise ValueError('Disc target changed')
  row.update(disc_bytes=(B.OUTPUT/name).stat().st_size,disc_sha256=b['outputs'][name],bytes=(B.OUTPUT/component).stat().st_size,sha256=sha256_file(B.OUTPUT/component))
 data.update(version=VERSION,scope='Nine read-only inherited native installed targets; no installed data modified.')
 return data

def checked():
 r=json.loads(B.PROOF.read_text('utf8'));image=json.loads(IMAGE.with_suffix('.json').read_text('utf8'))
 if r['build_sha256']!=sha256_file(B.OUTPUT/'build.json')or image['version']!=VERSION or image['files_verified_each_tree']!=82:raise ValueError('Build/image checks missing')
 if(r['packaged_story_records_verified'],r['packaged_voice_strings_verified'],r['native_heading_readback']['native_stage_records'],r['native_heading_readback']['native_encoding_cases'],r['native_caption_readback']['old_cases'],r['native_caption_readback']['fixed_cases'],r['inherited_lookup_cases'])!=(1,1,375,750,64,64,47):raise ValueError('Native/readback checks incomplete')
 if len(r['screenshots'])!=6 or not r['preview']or not r['font_archive_unchanged']or not r['scenario_chart_archive_unchanged']:raise ValueError('Evidence missing')
 if json.loads(CACHE.read_text('utf8'))!=cache():raise ValueError('Cache metadata stale')
 path=ROOT/'work/output/scratch/screenshot-0.5.60-tests.log';raw=path.read_bytes();text=raw.decode('utf-16'if raw[:2]in(b'\xff\xfe',b'\xfe\xff')else'utf-8-sig');m=re.search(r'Ran (\d+) tests[^\r\n]*\r?\n\s*OK',text)
 if not m or int(m[1])<50:raise ValueError('Focused regression checks missing')
 return r,image,dict(run=int(m[1]),passed=int(m[1]),log_sha256=sha256_file(path))

def config():
 checked();parent,sources=P.inputs();out={k:parent['manifest'][k]for k in('game_id','game_name','platform')};out.update(version=VERSION,source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),patches=[])
 for s in sources:
  if s['path'].stat().st_size!=s['bytes']:raise ValueError('Source size changed')
  out['patches'].append(dict(patch=f"SRW-Z3-2-PS3-English-{VERSION}-from-{s['version']}.xdelta",edition='jp-bljs10299',language='en',source_version=s['version'],source_format='iso',target_format='iso',source=str(s['path']),target=str(IMAGE)))
 return out

def seal():
 sys.path.insert(0,str(SDK));from retro_trans.release import validate_directory
 manifest=validate_directory(FOLDER/'artifacts');r,image,tests=checked();_,sources=P.inputs();expected={s['version']:s for s in sources}
 if len(manifest['patches'])!=3 or{p['source_version']for p in manifest['patches']}!=set(expected):raise ValueError('Three routes required')
 for p in manifest['patches']:
  s=expected[p['source_version']]
  if(p['source_sha256'],p['source_bytes'])!=(s['sha256'],s['bytes'])or(p['target_sha256'],p['target_bytes'])!=(image['sha256'],image['bytes']):raise ValueError('Delivery identity changed')
 return dict(schema=1,version=VERSION,publication='pending_explicit_user_consent',github_release_created=False,runtime_verified=False,source_commit=manifest['source_commit'],platform='PS3/RPCS3',iso=image,manifest=manifest,validation=json.loads((FOLDER/'artifacts/VALIDATION.json').read_text('utf8')),focused_tests=tests,final_readback_sha256=sha256_file(B.PROOF),release_tool_version='0.5.4',cache_map_sha256=sha256_file(CACHE),inherited_seal_sha256=sha256_file(ROOT/'work/ui/local_release_0.5.59.json'),install_guide='docs/SCREENSHOT_FIXES_0.5.60.md',assets=[dict(name=p.name,bytes=p.stat().st_size,sha256=sha256_file(p))for p in sorted((FOLDER/'artifacts').iterdir())])

def main():
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=('cache','config','seal'));ap.add_argument('--apply',action='store_true');a=ap.parse_args();out=cache()if a.action=='cache'else config()if a.action=='config'else seal()
 print(VERSION,a.action,'prepared; no installation/publication.')
 if not a.apply:print('DRY RUN: no metadata written.');return
 path=CACHE if a.action=='cache'else FOLDER/'release-local.json'if a.action=='config'else READY
 if path.exists():raise ValueError('Preserve delivery metadata')
 write_json(path,out)
if __name__=='__main__':main()
