"""Prepare/seal three official Retro Trans routes without publishing."""
import argparse,json,re,subprocess,sys
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review57_build as B,release_prepare55 as P,review56_cache as C,ui_hook as H
VERSION=B.VERSION;SDK=P.SDK;FOLDER=ROOT/'work/output/releases'/VERSION
IMAGE=ROOT/f'work/output/iso/{VERSION}/Tengoku-hen-English-{VERSION}.iso'
READY=ROOT/f'work/ui/local_release_{VERSION}.json';CACHE=ROOT/'work/ui/review57_cache_files.json'

def cache():
 data=C.plan();b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));old=(B.BASE/'EBOOT.BIN').read_bytes();elf=(B.OUTPUT/'EBOOT.BIN').read_bytes()
 prior=H._reader(old,H._headers(old)[2]);rd=H._reader(elf,H._headers(elf)[2])
 for row in data['files']:
  va=int(row['native_record_va'],16)
  if rd(va,16)!=prior(va,16):raise ValueError('Install record changed')
  name=row['archive'];component=row['installed_component']
  if sha256_file(B.OUTPUT/name)!=b['outputs'][name]:raise ValueError('Disc component changed')
  row.update(disc_bytes=(B.OUTPUT/name).stat().st_size,disc_sha256=b['outputs'][name],bytes=(B.OUTPUT/component).stat().st_size,sha256=sha256_file(B.OUTPUT/component))
 data.update(version=VERSION,scope='Read-only target hashes for retesting all carried public fixes; installed files untouched.')
 return data

def checked():
 proof=json.loads(B.PROOF.read_text('utf8'));image=json.loads(IMAGE.with_suffix('.json').read_text('utf8'))
 if proof['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Build metadata changed')
 if image['version']!=VERSION or image['files_verified_each_tree']!=82:raise ValueError('Incomplete image verification')
 if(proof['fresh_source_widget_comparisons'],proof['native_lookup_cases'],proof['inherited_lookup_cases'])!=(4803,4,36):raise ValueError('Incomplete widget/native lookup checks')
 if len(proof['native_counters'])!=12 or len(proof['gold_cases'])!=8 or len(proof['screenshots'])!=3:raise ValueError('Evidence missing')
 if not proof['stage_and_voices_unchanged']or not proof['full_font_archive_unchanged']or not proof['preview']:raise ValueError('Inheritance/preview missing')
 if json.loads(CACHE.read_text('utf8'))!=cache():raise ValueError('Cache guide stale')
 path=ROOT/f'work/output/scratch/compact-{VERSION}-tests.log';raw=path.read_bytes();text=raw.decode('utf-16'if raw[:2]in(b'\xff\xfe',b'\xfe\xff')else'utf-8-sig')
 m=re.search(r'Ran (\d+) tests[^\r\n]*\r?\n\s*OK(?: \(skipped=(\d+)\))?',text)
 if not m or int(m[1])<52:raise ValueError('Focused regression checks missing')
 return proof,image,dict(run=int(m[1]),passed=int(m[1])-int(m[2]or 0),skipped=int(m[2]or 0),log_sha256=sha256_file(path))

def config():
 checked();parent,sources=P.inputs();out={k:parent['manifest'][k]for k in('game_id','game_name','platform')}
 out.update(version=VERSION,source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),patches=[])
 for s in sources:
  if s['path'].stat().st_size!=s['bytes']:raise ValueError('Source ISO size differs')
  out['patches'].append(dict(patch=f"SRW-Z3-2-PS3-English-{VERSION}-from-{s['version']}.xdelta",edition='jp-bljs10299',language='en',source_version=s['version'],source_format='iso',target_format='iso',source=str(s['path']),target=str(IMAGE)))
 return out

def seal():
 sys.path.insert(0,str(SDK));from retro_trans.release import validate_directory
 manifest=validate_directory(FOLDER/'artifacts');proof,image,tests=checked();parent,sources=P.inputs();expected={s['version']:s for s in sources}
 if len(manifest['patches'])!=3 or {p['source_version']for p in manifest['patches']}!=set(expected):raise ValueError('All three public routes required')
 for p in manifest['patches']:
  s=expected[p['source_version']]
  if(p['source_sha256'],p['source_bytes'])!=(s['sha256'],s['bytes']):raise ValueError('Wrong source identity')
  if(p['target_sha256'],p['target_bytes'])!=(image['sha256'],image['bytes']):raise ValueError('Wrong target identity')
 return dict(schema=1,version=VERSION,publication='pending_explicit_user_consent',github_release_created=False,runtime_verified=False,
  source_commit=manifest['source_commit'],platform='PS3/RPCS3',iso=image,manifest=manifest,
  validation=json.loads((FOLDER/'artifacts/VALIDATION.json').read_text('utf8')),focused_tests=tests,
  final_readback_sha256=sha256_file(B.PROOF),release_tool_version='0.5.4',cache_map_sha256=sha256_file(CACHE),
  inherited_seal_sha256=sha256_file(ROOT/'work/ui/local_release_0.5.56.json'),install_guide='docs/COMPACT_PANELS_0.5.57.md',
  assets=[dict(name=p.name,bytes=p.stat().st_size,sha256=sha256_file(p))for p in sorted((FOLDER/'artifacts').iterdir())])

def main():
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=('cache','config','seal'));ap.add_argument('--apply',action='store_true');a=ap.parse_args()
 out=cache()if a.action=='cache'else config()if a.action=='config'else seal()
 print('0.5.57',a.action,'prepared; no installation or GitHub publication.')
 if not a.apply:print('DRY RUN: no metadata written.');return
 path=CACHE if a.action=='cache'else FOLDER/'release-local.json'if a.action=='config'else READY
 if path.exists():raise ValueError('Preserve delivery metadata')
 write_json(path,out)
if __name__=='__main__':main()
