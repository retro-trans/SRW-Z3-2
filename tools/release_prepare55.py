"""Prepare/seal three verified Retro Trans overlap-fix routes; never publish."""
import argparse,json,re,subprocess,sys
from tools.common import ROOT,sha256_file,write_json
from tools import review55_build as B,release_prepare51 as P
VERSION=B.VERSION
FOLDER=ROOT/'work/output/releases'/VERSION
SDK=ROOT/'work/output/release-tools-v0.5.4'
IMAGE=ROOT/f'work/output/iso/{VERSION}/Tengoku-hen-English-{VERSION}.iso'
READY=ROOT/f'work/ui/local_release_{VERSION}.json'

def checked():
 proof=json.loads(B.PROOF.read_text('utf8'));image=json.loads(IMAGE.with_suffix('.json').read_text('utf8'))
 if proof['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Candidate build metadata changed')
 if image['files_verified_each_tree']!=82 or image['version']!=VERSION:raise ValueError('Incomplete image verification')
 if proof.get('fresh_source_widget_comparisons')!=4803 or proof.get('native_lookup_cases')!=9:raise ValueError('Final layout proof missing')
 if len(proof['parts']['name_fields'])!=79 or not proof.get('full_font_archive_unchanged'):raise ValueError('Part/font verification missing')
 if not proof.get('preview')or len(proof.get('screenshots',[]))!=5:raise ValueError('Visual evidence missing')
 path=ROOT/f'work/output/scratch/overlap-{VERSION}-tests.log';raw=path.read_bytes();text=raw.decode('utf-16'if raw[:2]in(b'\xff\xfe',b'\xfe\xff')else'utf-8-sig')
 match=re.search(r'Ran (\d+) tests[^\r\n]*\r?\n\s*OK(?: \(skipped=(\d+)\))?',text)
 if not match or int(match[1])<58:raise ValueError('58 focused passing tests required')
 return proof,image,dict(run=int(match[1]),passed=int(match[1])-int(match[2]or 0),skipped=int(match[2]or 0),log_sha256=sha256_file(path))

def inputs():
 _,sources=P.inputs();parent=json.loads((ROOT/'work/ui/local_release_0.5.51.json').read_text('utf8'))
 sources.append(dict(version='0.5.51',path=ROOT/'work/output/iso/0.5.51/Tengoku-hen-English-0.5.51.iso',sha256=parent['iso']['sha256'],bytes=parent['iso']['bytes']))
 return parent,sources

def config():
 checked();parent,sources=inputs();m=parent['manifest'];out={k:m[k]for k in ('game_id','game_name','platform')}
 out.update(version=VERSION,source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),patches=[])
 for s in sources:
  if s['path'].stat().st_size!=s['bytes']:raise ValueError('Source image size differs')
  out['patches'].append(dict(patch=f"SRW-Z3-2-PS3-English-{VERSION}-from-{s['version']}.xdelta",edition='jp-bljs10299',language='en',source_version=s['version'],source_format='iso',target_format='iso',source=str(s['path']),target=str(IMAGE)))
 return out

def seal():
 sys.path.insert(0,str(SDK));from retro_trans.release import validate_directory
 assets=FOLDER/'artifacts';manifest=validate_directory(assets);proof,image,tests=checked();parent,sources=inputs();expected={s['version']:s for s in sources}
 if len(manifest['patches'])!=3 or {p['source_version']for p in manifest['patches']}!=set(expected):raise ValueError('Three public source routes required')
 for p in manifest['patches']:
  s=expected[p['source_version']]
  if(p['source_sha256'],p['source_bytes'])!=(s['sha256'],s['bytes']):raise ValueError('Incorrect source identity')
  if(p['target_sha256'],p['target_bytes'])!=(image['sha256'],image['bytes']):raise ValueError('Incorrect target identity')
 return dict(schema=1,version=VERSION,publication='pending_explicit_user_consent',github_release_created=False,
  source_commit=manifest['source_commit'],runtime_verified=False,platform='PS3/RPCS3',iso=image,
  manifest=manifest,validation=json.loads((assets/'VALIDATION.json').read_text('utf8')),focused_tests=tests,
  inherited_parent_regression=parent.get('regression_tests'),final_readback_sha256=sha256_file(B.PROOF),
  release_tool_version='0.5.4',release_tool_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=SDK,text=True).strip(),
  install_guide='docs/UI_OVERLAP_0.5.55.md',assets=[dict(name=p.name,bytes=p.stat().st_size,sha256=sha256_file(p))for p in sorted(assets.iterdir())])

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('action',choices=('config','seal'));ap.add_argument('--apply',action='store_true');a=ap.parse_args();out=config()if a.action=='config'else seal()
 print('0.5.55 public delivery: original, 0.5.44 and 0.5.51; no installation or GitHub publication.')
 if not a.apply:print('DRY RUN: no release metadata written.');return
 path=FOLDER/'release-local.json'if a.action=='config'else READY
 if path.exists():raise ValueError('Preserve existing release metadata')
 write_json(path,out)
if __name__=='__main__':main()
