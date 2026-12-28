"""Match incoming archives to the English workset and test local PS3 DLC bundles."""
import argparse
import json
import shutil
import tempfile
import zipfile

from retro_trans import ps3_dlc as sdk
from retro_trans.core import engine_context, encode, PatchError
from tools import dlc_build as build, dlc_text
from tools.common import ROOT, sha256_file, sha256, write_json

OUT = ROOT / 'work/output/english-dlc'
VERSIONS = ('0.5.60', '0.5.62')


def info(path):
    return dict(bytes=path.stat().st_size, sha256=sha256_file(path))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def profile(version):
    base = ROOT / 'work/output/builds' / version
    game = json.loads((base / 'build.json').read_text('utf8'))
    seal = json.loads((ROOT / f'work/ui/local_release_{version}.json').read_text('utf8'))
    files = {name: info(base/name) for name in ('EBOOT.BIN', 'TPACKPS3.CPK')}
    for name, identity in files.items():
        require(identity['sha256'] == game['outputs'][name], name)
    proof = json.loads((ROOT / f'work/ui/review{version[-2:]}_verified_{version}.json').read_text('utf8'))
    require(proof['build_sha256'] == sha256_file(base/'build.json'), version)
    iso = {k: seal['iso'][k] for k in ('bytes', 'sha256')}
    return dict(schema=sdk.SCHEMA, game_id='srw-z3-tengoku-ps3',
                name='SRW Z3 Tengoku-hen PS3 DLC', version=version,
                disc_id='BLJS10299', dlc_title_id='NPJB00692',
                base=dict(version=version, iso=iso, files=files), packs=[])


def package(stage, version, data, originals, deltas):
    folder = stage/version
    folder.mkdir()
    raw = (json.dumps(sdk.validate(data), indent=2)+'\n').encode()
    (folder/sdk.PROFILE).write_bytes(raw)
    bundle = folder / ('SRW-Z3-2-v'+version+sdk.SUFFIX)
    with zipfile.ZipFile(bundle, 'x', zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(sdk.PROFILE, raw)
        for row in data['packs']:
            name = row['patch']['name']
            archive.write(deltas/name, name)
    base = ROOT/'work/output/builds'/version
    target = folder/'English'
    sdk.apply(originals, base, target, bundle=bundle)
    for row in data['packs']:
        require(info(target/row['file']) == row['target'], row['file'])
    subset = deltas/('subset-'+version)
    subset.mkdir()
    for source, name in ((originals,'DLC2313.EDAT'), (target,'DLC2320.EDAT')):
        shutil.copyfile(source/name, subset/name)
    result = deltas/('result-'+version)
    sdk.apply(subset, base, result, bundle=bundle)
    require({p.name for p in result.glob('*.EDAT')} == {p.name for p in subset.iterdir()}, 'subset')
    for path in result.glob('*.EDAT'):
        require(info(path) == info(target/path.name), 'subset content')
    other = next(v for v in VERSIONS if v != version)
    try:
        sdk.base_files(base.parent/other, data)
    except PatchError:
        pass
    else:
        raise ValueError('Wrong base accepted')
    write_json(folder/'DLC-VALIDATION.json', dict(schema=1, profile_sha256=sha256(raw),
        roundtrips=len(data['packs']), all_passed=True, installed=False,
        subset_and_current=True, wrong_base_rejected=True, hardware_gameplay_verified=False,
        public_downloads_verified=False))
    (folder/'DLC-SHA256SUMS.txt').write_text(''.join(
        sha256_file(p)+'  '+p.name+'\n' for p in sorted(folder.iterdir()) if p.is_file()), 'ascii')
    print(version, bundle.name, info(bundle), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    incoming = [sha256_file(p) for p in (ROOT/'incoming').glob('*(DLC).zip')]
    inventory = dlc_text.inventory()['packages']
    require(sorted(incoming) == sorted(p['zip_sha256'] for p in inventory)
            and len(set(incoming)) == 32, 'Incoming DLC inventory differs')
    profiles = {v: profile(v) for v in VERSIONS}
    plans = [build.plan(v) for v in VERSIONS]
    plan = plans[-1]
    require(plans[0]['packages'] == plan['packages'], 'Base-dependent rendering differs')
    plan['supported_base_versions'] = list(VERSIONS)
    print('Matched 32 incoming archives. Both versions render identically.', plan['coverage'], flush=True)
    if not args.apply:
        print('Dry run. Would write', OUT)
        return
    require(not OUT.exists(), 'Preserve existing output')
    with tempfile.TemporaryDirectory(dir=OUT.parent) as tmp:
        from pathlib import Path
        temp = Path(tmp)
        stage, originals, deltas = temp/'ready', temp/'sources', temp/'deltas'
        for folder in (stage, originals, deltas):
            folder.mkdir()
        build.build(plan, temp/'built', VERSIONS[-1])
        with engine_context() as engine:
            for item in plan['packages']:
                p = item['source']
                code = p['code']
                name = code+'.EDAT'
                source = build.dlc.WORK/code/'package/USRDIR/DLC'/name
                target = temp/'built'/code/name
                require(sha256_file(source) == p['edat_sha256'], code)
                shutil.copyfile(source, originals/name)
                patch = deltas/(code+'.xdelta')
                encode(engine, source, target, patch)
                for data in profiles.values():
                    data['packs'].append(dict(file=name, content_id=p['content_id'],
                        source=info(source), target=info(target), patch=dict(name=patch.name, **info(patch))))
        for version, data in profiles.items():
            package(stage, version, data, originals, deltas)
        stage.rename(OUT)


if __name__ == '__main__':
    main()
