"""Prepare the requested 0.5.60 delivery revision without rebuilding game data.

Dry-run by default. --apply writes a separate revision directory and registered
library candidate, preserving the original release seal and all patch bytes.
"""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'work/output/releases/0.5.60'
VITA = ROOT / 'work/output/vita/releases/0.1.4'
MIRRORS = {
    'SRW-Z3-Tengoku-v0.1.4-Vita-PKG-patches.zip': ('SRW-Z3-Tengoku-Vita-PKG-0.1.4.zip', '64ac439338d6b4418ef1d06e382a7b0fa767700e2d78967d245aa84f0d52ef16'),
    'SRW-Z3-Tengoku-v0.1.4-Vita-rePatch-patches.zip': ('SRW-Z3-Tengoku-Vita-rePatch-0.1.4.zip', '6573a29ddfb288f483c6fa741fcf816ee388f4084d4cecb1849612c0fe76a179'),
    'VITA-PKG.json': ('VITA-0.1.4-PKG.json', '83932045c3979232f269ef19860d207284a727bee39458bb501a1f585c8b7574'),
    'VITA-REPATCH.json': ('VITA-0.1.4-REPATCH.json', '602675c6c3930b36e11c89c955272793d6c2ac5c49c222ec902d3efd749fafc2'),
    'VALIDATION.json': ('VITA-0.1.4-VALIDATION.json', '41cc08198be46f7f9b6e0d1f038477948e1e921cb5bac5739f0c3f4e64baf82b'),
    'README-VITA.txt': ('README-VITA-0.1.4.txt', 'e65ddc9175a9d169a5ea0967b1dce5be457f1343c8e89b394596f9c35a5df7e0'),
}


def sha(path):
    return hashlib.file_digest(path.open('rb'), 'sha256').hexdigest()


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    previous = BASE / 'artifacts'
    output = BASE / 'automatic/artifacts'
    manifest = json.loads((previous / 'BUILD-MANIFEST.json').read_text('utf-8'))
    proof = json.loads((previous / 'VALIDATION.json').read_text('utf-8'))
    assert proof['manifest_sha256'] == sha(previous / 'BUILD-MANIFEST.json')
    removed = [p for p in manifest['patches'] if p['source_version'] == '0.5.44']
    assert len(removed) == 1
    manifest['patches'] = [p for p in manifest['patches'] if p not in removed]
    assert {p['source_version'] for p in manifest['patches']} == {'original', '0.5.51'}
    package_id = dict(platform='PS3', kind='title-id', id='BLJS10299')
    manifest['package_ids'] = [package_id]
    names = {p['patch'] for p in manifest['patches']}
    proof['patches'] = [p for p in proof['patches'] if p['patch'] in names]
    assert len(proof['patches']) == 2
    for p in manifest['patches']:
        path = previous / p['patch']
        assert sha(path) == p['patch_sha256'] and path.stat().st_size == p['patch_bytes']
    for old, (_, digest) in MIRRORS.items():
        assert sha(VITA / old) == digest, old
    library = json.loads((BASE / 'automatic/live-game-library.json').read_text('utf-8'))
    game, = [g for g in library['games'] if g['game_id'] == manifest['game_id']]
    if package_id not in game['package_ids']:
        game['package_ids'].append(package_id)
    plan = dict(removed_patch=removed[0]['patch'], sources=sorted(p['source_version'] for p in manifest['patches']),
                package_id=package_id, vita_version='0.1.4', vita_aliases=MIRRORS,
                original_manifest_sha256=sha(previous / 'BUILD-MANIFEST.json'),
                output=str(output), preserves_game_patch_bytes=True)
    print(json.dumps(plan, indent=2))
    if not args.apply:
        return
    output.mkdir(exist_ok=False)
    for name in names:
        shutil.copyfile(previous / name, output / name)
    for old, (new, _) in MIRRORS.items():
        shutil.copyfile(VITA / old, output / new)
    write(output / 'BUILD-MANIFEST.json', manifest)
    proof['manifest_sha256'] = sha(output / 'BUILD-MANIFEST.json')
    write(output / 'VALIDATION.json', proof)
    sums = ''.join(sha(p) + '  ' + p.name + '\n' for p in sorted(output.iterdir()))
    (output / 'SHA256SUMS.txt').write_text(sums, encoding='utf-8')
    write(BASE / 'automatic/game-library.json', library)
    write(BASE / 'automatic/REVISION-PLAN.json', plan)
    print('Prepared', len(list(output.iterdir())), 'assets')


if __name__ == '__main__':
    main()
