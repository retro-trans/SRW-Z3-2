"""Read-only native install mappings for this release's five changed cache assets."""
import argparse,json,struct
from tools.common import ROOT,sha256,sha256_file,write_json
from tools import ui_hook as H,review56_build as B
RECORDS={'RPW_DATA.CPK':(0xa1b224,'DATA0014.DAT'),'AIDDATAPACK.CPK':(0xa1b234,'DATA0020.DAT'),
 'EFFPS3.CPK':(0xa1b244,'DATA0030.DAT'),'SRVC.BIN':(0xa1b2b4,'DATA0046.DAT'),'STGZ3OF2.SDAT':(0xa1b3a4,'DATA0150.DAT')}
DEST=ROOT/'work/ui/review56_cache_files.json'

def plan():
 original=H.PREPARED.read_bytes();elf=(B.OUTPUT/'EBOOT.BIN').read_bytes();rd=H._reader(original,H._headers(original)[2]);final=H._reader(elf,H._headers(elf)[2]);b=json.loads((B.OUTPUT/'build.json').read_text('utf8'));rows=[]
 for name,(va,filename)in RECORDS.items():
  source=rd(va,16)
  if final(va,16)!=source:raise ValueError('Install record changed')
  a,z,p,flag=struct.unpack('>4I',source);path,folder,dest=[rd(v,150).split(b'\0')[0].decode('ascii')for v in(a,z,p)]
  if path.rsplit('/',1)[-1]!=name or folder!='/INSCO/'or dest!=filename or flag!=1:raise ValueError('Native install binding differs')
  if sha256_file(B.OUTPUT/name)!=b['outputs'][name]:raise ValueError('Prepared file changed')
  component='STGZ3OF2.cpk'if name=='STGZ3OF2.SDAT'else name
  digest=sha256_file(B.OUTPUT/component)
  if name=='STGZ3OF2.SDAT'and digest!=b['incremental_build']['archive_isolation']['STGZ3OF2.cpk']['output_sha256']:raise ValueError('Decoded stage cache target changed')
  rows.append(dict(archive=name,disc_path=path.replace('/app_home/','/PS3_GAME/USRDIR/'),disc_bytes=(B.OUTPUT/name).stat().st_size,disc_sha256=b['outputs'][name],
   installed_relative_path='dev_hdd0/game/BLJS10299_DATA/USRDIR/INSCO/'+filename,
   installed_component=component,installed_format='decoded CPK'if name=='STGZ3OF2.SDAT'else'unchanged archive bytes',
   bytes=(B.OUTPUT/component).stat().st_size,sha256=digest,native_record_va=hex(va),native_record_sha256=sha256(source)))
 observed=ROOT.__class__('E:/RPCS3/dev_hdd0/game/BLJS10299_DATA/USRDIR/INSCO/DATA0150.DAT');evidence=None
 if observed.exists():
  with observed.open('rb')as stream:header=stream.read(16)
  evidence=dict(path=str(observed),bytes=observed.stat().st_size,header_hex=header.hex(),read_only=True,format='CPK'if header.startswith(b'CPK ')else'unconfirmed')
 return dict(schema=2,version=B.VERSION,scope='Native install mapping, disc and logical cache targets; no installed files modified.',
  stage_format_evidence=evidence,
  files=rows,installed_files_changed=False,saves_trophies_dlc_and_large_audio_changed=False)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');a=ap.parse_args();data=plan()
 for row in data['files']:print(row['archive'],'->',row['installed_relative_path'].rsplit('/',1)[-1],row['bytes'],row['sha256'])
 if a.apply:write_json(DEST,data)
 else:print('DRY RUN: no metadata written or installed files changed.')
if __name__=='__main__':main()
