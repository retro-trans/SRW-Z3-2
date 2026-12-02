"""Seal official Retro Trans delivery and eight native cache target mappings."""
import argparse,json,re,struct,subprocess,sys
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import review58_build as B,release_prepare55 as P,review56_cache as C,ui_hook as H
VERSION=B.VERSION;SDK=P.SDK;FOLDER=ROOT/'work/output/releases'/VERSION
IMAGE=ROOT/f'work/output/iso/{VERSION}/Tengoku-hen-English-{VERSION}.iso'
READY=ROOT/f'work/ui/local_release_{VERSION}.json';CACHE=ROOT/'work/ui/review58_cache_files.json'

def cache():
 data=C.plan();b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();original=H.PREPARED.read_bytes();src=H._reader(original,H._headers(original)[2]);rd=H._reader(elf,H._headers(elf)[2]);found={}
 for va in range(0xa1b000,0xa1b510,4):
  try:
   raw=src(va,16);a,z,p,flag=struct.unpack('>4I',raw)
   if flag!=1:continue
   path,folder,dest=[src(v,150).split(b'\0')[0].decode('ascii')for v in(a,z,p)]
  except(ValueError,UnicodeDecodeError,KeyError,struct.error):continue
  name=path.rsplit('/',1)[-1]
  if folder!='/INSCO/'or name not in('MTZKN_PT.CPK','MTZKN_RT.CPK','MTZKN_KW.CPK'):continue
  if name in found:raise ValueError('Ambiguous Library install record')
  found[name]=dict(archive=name,disc_path=path.replace('/app_home/','/PS3_GAME/USRDIR/'),installed_relative_path='dev_hdd0/game/BLJS10299_DATA/USRDIR/INSCO/'+dest,
   installed_component=name,installed_format='unchanged archive bytes',native_record_va=hex(va),native_record_sha256=sha256(raw))
 if len(found)!=3:raise ValueError('Library install mapping incomplete')
 data['files']+=list(found.values())
 for row in data['files']:
  va=int(row['native_record_va'],16)
  if rd(va,16)!=src(va,16):raise ValueError('Install record changed')
  name=row['archive'];component=row['installed_component']
  if sha256_file(B.OUTPUT/name)!=b['outputs'][name]:raise ValueError('Disc component changed')
  row.update(disc_bytes=(B.OUTPUT/name).stat().st_size,disc_sha256=b['outputs'][name],bytes=(B.OUTPUT/component).stat().st_size,sha256=sha256_file(B.OUTPUT/component))
 data.update(version=VERSION,scope='Read-only targets including Library names, battle captions and decoded stage; no installed data changed.',saves_trophies_dlc_and_large_audio_changed=False)
 return data

def checked():
 proof=json.loads(B.PROOF.read_text('utf8'));image=json.loads(IMAGE.with_suffix('.json').read_text('utf8'))
 if proof['build_sha256']!=sha256_file(B.OUTPUT/'build.json'):raise ValueError('Build metadata changed')
 if image['version']!=VERSION or image['files_verified_each_tree']!=82:raise ValueError('Incomplete image verification')
 if(proof['fresh_source_widget_comparisons'],proof['native_lookup_cases'],proof['packaged_stage_records_verified'],proof['packaged_library_records_verified'],proof['packaged_voice_strings_verified'])!=(4803,47,54,19,3):raise ValueError('Compiled text/native checks missing')
 if len(proof['caption_native'])!=2 or len(proof['screenshots'])!=4 or not proof['preview']or not proof['full_font_archive_unchanged']:raise ValueError('Evidence missing')
 if json.loads(CACHE.read_text('utf8'))!=cache():raise ValueError('Cache targets stale')
 path=ROOT/f'work/output/scratch/names-heading-{VERSION}-tests.log';raw=path.read_bytes();text=raw.decode('utf-16'if raw[:2]in(b'\xff\xfe',b'\xfe\xff')else'utf-8-sig');m=re.search(r'Ran (\d+) tests[^\r\n]*\r?\n\s*OK',text)
 if not m or int(m[1])<57:raise ValueError('Focused regression checks missing')
 return proof,image,dict(run=int(m[1]),passed=int(m[1]),log_sha256=sha256_file(path))

def config():
 checked();parent,sources=P.inputs();out={k:parent['manifest'][k]for k in('game_id','game_name','platform')};out.update(version=VERSION,source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),patches=[])
 for s in sources:
  if s['path'].stat().st_size!=s['bytes']:raise ValueError('Source size differs')
  out['patches'].append(dict(patch=f"SRW-Z3-2-PS3-English-{VERSION}-from-{s['version']}.xdelta",edition='jp-bljs10299',language='en',source_version=s['version'],source_format='iso',target_format='iso',source=str(s['path']),target=str(IMAGE)))
 return out

def seal():
 sys.path.insert(0,str(SDK));from retro_trans.release import validate_directory
 manifest=validate_directory(FOLDER/'artifacts');proof,image,tests=checked();_,sources=P.inputs();expected={s['version']:s for s in sources}
 if len(manifest['patches'])!=3 or {p['source_version']for p in manifest['patches']}!=set(expected):raise ValueError('All three public routes required')
 for p in manifest['patches']:
  s=expected[p['source_version']]
  if(p['source_sha256'],p['source_bytes'])!=(s['sha256'],s['bytes'])or(p['target_sha256'],p['target_bytes'])!=(image['sha256'],image['bytes']):raise ValueError('Wrong input/output identity')
 return dict(schema=1,version=VERSION,publication='pending_explicit_user_consent',github_release_created=False,runtime_verified=False,
  source_commit=manifest['source_commit'],platform='PS3/RPCS3',iso=image,manifest=manifest,validation=json.loads((FOLDER/'artifacts/VALIDATION.json').read_text('utf8')),
  focused_tests=tests,final_readback_sha256=sha256_file(B.PROOF),release_tool_version='0.5.4',cache_map_sha256=sha256_file(CACHE),
  inherited_seal_sha256=sha256_file(ROOT/'work/ui/local_release_0.5.57.json'),install_guide='docs/NAMES_HEADING_0.5.58.md',
  assets=[dict(name=p.name,bytes=p.stat().st_size,sha256=sha256_file(p))for p in sorted((FOLDER/'artifacts').iterdir())])

def main():
 ap=argparse.ArgumentParser();ap.add_argument('action',choices=('cache','config','seal'));ap.add_argument('--apply',action='store_true');a=ap.parse_args();out=cache()if a.action=='cache'else config()if a.action=='config'else seal()
 print(VERSION,a.action,'prepared; no installation or GitHub publication.')
 if a.action=='cache':print([(r['archive'],r['installed_relative_path'].rsplit('/',1)[-1],r['bytes'])for r in out['files']])
 if not a.apply:print('DRY RUN: no metadata written.');return
 path=CACHE if a.action=='cache'else FOLDER/'release-local.json'if a.action=='config'else READY
 if path.exists():raise ValueError('Preserve delivery metadata')
 write_json(path,out)
if __name__=='__main__':main()
