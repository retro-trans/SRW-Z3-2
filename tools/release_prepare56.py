"""Prepare and seal three complete-image Retro Trans routes; never publish."""
import argparse,json,re,subprocess,sys
from tools.common import ROOT,sha256_file,write_json
from tools import review56_build as B,release_prepare55 as P
VERSION=B.VERSION;SDK=P.SDK;FOLDER=ROOT/'work/output/releases'/VERSION
IMAGE=ROOT/f'work/output/iso/{VERSION}/Tengoku-hen-English-{VERSION}.iso'
READY=ROOT/f'work/ui/local_release_{VERSION}.json'

def checked():
 proof=json.loads(B.PROOF.read_text('utf8'));image=json.loads(IMAGE.with_suffix('.json').read_text('utf8'))
 if proof['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Build metadata changed')
 if image['version']!=VERSION or image['files_verified_each_tree']!=82:raise ValueError('Complete ISO checks missing')
 if proof['fresh_source_widget_comparisons']!=4803 or proof['native_lookup_cases']!=36 or proof['packaged_dialogue_records_verified']!=11:raise ValueError('Incomplete screenshot verification')
 if len(proof['screenshots'])!=6 or not proof['full_font_archive_unchanged']or not proof['preview']:raise ValueError('Evidence missing')
 cache=json.loads((ROOT/'work/ui/review56_cache_files.json').read_text('utf8'))
 if len(cache['files'])!=5 or not any(r['installed_relative_path'].endswith('/DATA0150.DAT')for r in cache['files']):raise ValueError('Stage cache retest mapping missing')
 for row in cache['files']:
  if row['disc_sha256']!=proof['outputs'][row['archive']]:raise ValueError('Cache guide disc target hash differs')
  if row['sha256']!=sha256_file(B.OUTPUT/row['installed_component']):raise ValueError('Cache guide logical target hash differs')
  if row['archive']=='STGZ3OF2.SDAT'and row['sha256']!=proof['archive_isolation']['STGZ3OF2.cpk']['output_sha256']:raise ValueError('Decoded stage target hash differs')
 path=ROOT/f'work/output/scratch/screenshot-{VERSION}-tests.log';raw=path.read_bytes();text=raw.decode('utf-16'if raw[:2]in(b'\xff\xfe',b'\xfe\xff')else'utf-8-sig')
 match=re.search(r'Ran (\d+) tests[^\r\n]*\r?\n\s*OK',text)
 if not match or int(match[1])<72:raise ValueError('72 focused passing tests required')
 return proof,image,dict(run=int(match[1]),passed=int(match[1]),log_sha256=sha256_file(path))

def config():
 checked();parent,sources=P.inputs();out={k:parent['manifest'][k]for k in ('game_id','game_name','platform')}
 out.update(version=VERSION,source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),patches=[])
 for source in sources:
  if source['path'].stat().st_size!=source['bytes']:raise ValueError('Source ISO size differs')
  out['patches'].append(dict(patch=f"SRW-Z3-2-PS3-English-{VERSION}-from-{source['version']}.xdelta",edition='jp-bljs10299',language='en',
   source_version=source['version'],source_format='iso',target_format='iso',source=str(source['path']),target=str(IMAGE)))
 return out

def seal():
 sys.path.insert(0,str(SDK));from retro_trans.release import validate_directory
 manifest=validate_directory(FOLDER/'artifacts');proof,image,tests=checked();parent,sources=P.inputs();expected={s['version']:s for s in sources}
 if len(manifest['patches'])!=3 or {p['source_version']for p in manifest['patches']}!=set(expected):raise ValueError('All three public routes required')
 for p in manifest['patches']:
  s=expected[p['source_version']]
  if(p['source_sha256'],p['source_bytes'])!=(s['sha256'],s['bytes']):raise ValueError('Wrong patch input')
  if(p['target_sha256'],p['target_bytes'])!=(image['sha256'],image['bytes']):raise ValueError('Wrong patch output')
 return dict(schema=1,version=VERSION,publication='pending_explicit_user_consent',github_release_created=False,runtime_verified=False,
  source_commit=manifest['source_commit'],iso=image,manifest=manifest,validation=json.loads((FOLDER/'artifacts/VALIDATION.json').read_text('utf8')),
  focused_tests=tests,final_readback_sha256=sha256_file(B.PROOF),release_tool_version='0.5.4',cache_map_sha256=sha256_file(ROOT/'work/ui/review56_cache_files.json'),
  install_guide='docs/SCREENSHOT_FIXES_0.5.56.md',assets=[dict(name=p.name,bytes=p.stat().st_size,sha256=sha256_file(p))for p in sorted((FOLDER/'artifacts').iterdir())])

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('action',choices=('config','seal'));ap.add_argument('--apply',action='store_true');a=ap.parse_args();out=config()if a.action=='config'else seal()
 print('0.5.56: original, public0.5.44 and public0.5.51 complete-image routes; publication pending consent.')
 if not a.apply:print('DRY RUN: no release metadata written.');return
 path=FOLDER/'release-local.json'if a.action=='config'else READY
 if path.exists():raise ValueError('Preserve immutable delivery metadata')
 write_json(path,out)
if __name__=='__main__':main()
