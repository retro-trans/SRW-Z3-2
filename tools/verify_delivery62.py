"""Check the prepared release against the current Automatic importer, locally."""
import argparse
import json
from urllib.parse import unquote

from retro_trans.catalog import Catalog, PatchError, RESOURCE_DIR
from retro_trans.catalog_builder import release_record
from retro_trans.game_library import PATH, read
from retro_trans.game_library_builder import release_entries, validate_release
from tools.common import ROOT, sha256_file, write_json
from tools.release_prepare62 import FOLDER, READY, VERSION


def verify():
    directory = FOLDER / 'artifacts'
    seal = json.loads(READY.read_text('utf8'))
    files = sorted(directory.iterdir())
    actual = [dict(name=p.name, bytes=p.stat().st_size, sha256=sha256_file(p)) for p in files]
    if actual != seal['assets'] or len(files) != 11:
        raise ValueError('Delivery differs from the sealed eleven-file package')

    class LocalClient:
        def read(self, url):
            return (directory / unquote(url.rsplit('/', 1)[1])).read_bytes()

        def download(self, asset, *args, **kwargs):
            return directory / asset.name

    repo = 'retro-trans/SRW-Z3-2'
    release = dict(tag_name='v' + VERSION, draft=False, prerelease=False, assets=[
        dict(id=i + 1, name=row['name'], size=row['bytes'], digest='sha256:' + row['sha256'],
             browser_download_url=f'https://github.com/{repo}/releases/download/v{VERSION}/' + row['name'])
        for i, row in enumerate(actual)])
    record = release_record(repo, release, LocalClient())
    data = json.loads((RESOURCE_DIR / 'catalog.json').read_text('utf8'))
    data['releases'].append(record)
    catalog = Catalog(data)
    plans = []
    for version in ('original', '0.5.60', '0.5.51'):
        source, = [n for n in catalog.nodes.values()
                   if n.id[0] == 'srw-z3-tengoku-ps3' and n.version == version]
        plan = catalog.plan(source)
        if plan.target.version != VERSION:
            raise ValueError('Automatic did not select the candidate')
        plans.append(dict(source=version, target=VERSION, patches=[e.asset.name for e in plan.edges]))
    old, = [n for n in catalog.nodes.values()
            if n.id[0] == 'srw-z3-tengoku-ps3' and n.version == '0.5.44']
    try:
        catalog.plan(old, VERSION)
    except PatchError:
        pass
    else:
        raise ValueError('The removed 0.5.44 route is reachable')
    library = read(PATH)
    if release_entries(repo, release, LocalClient(), FOLDER, library['games']):
        raise ValueError('The combined release changed Vita Automatic identity')
    for name in ('BUILD-MANIFEST.json', 'VITA-0.1.4-PKG.json', 'VITA-0.1.4-REPATCH.json'):
        validate_release(directory / name, repo, library)
    from tools.release_automatic60 import MIRRORS
    for _, (name, digest) in MIRRORS.items():
        if sha256_file(directory / name) != digest:
            raise ValueError('Published Vita mirror changed')
    return dict(schema=1, version=VERSION, publication='pending_explicit_user_consent',
                local_catalog_import_valid=True, automatic_plans=plans,
                old_0_5_44_route_absent=True, registered_package_ids_verified=True,
                vita_mirrors_unchanged=True, vita_automatic_retains_original_0_1_4_release=True,
                delivery_seal_sha256=sha256_file(READY), assets=len(files), no_release_created=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    result = verify()
    print(json.dumps(result, indent=2))
    if args.apply:
        dest = ROOT / 'work/ui/review62_delivery_verified.json'
        if dest.exists():
            raise ValueError('Preserve the existing delivery proof')
        write_json(dest, result)
    else:
        print('DRY RUN: no evidence written; no release or catalog published.')


if __name__ == '__main__':
    main()
