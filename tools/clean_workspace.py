"""Review and prune superseded local outputs; never prune authored data or Git."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import stat as filemode
import subprocess

from tools.common import ROOT, write_json

KEEP_PS3 = {'0.5.51', '0.5.52', '0.5.53', '0.5.54', '0.5.59', '0.5.60', '0.5.61', '0.5.62'}
KEEP_RELEASES = {'0.5.49', '0.5.51', '0.5.52', '0.5.53', '0.5.54', '0.5.62'}
RECORD_SUFFIXES = {'.json', '.txt', '.log', '.md', '.csv', '.png', '.jpg', '.jpeg', '.webp',
                   '.py', '.ps1', '.sh', '.bat', '.cmd', '.c', '.cpp', '.h', '.lua', '.patch'}
PLAN = ROOT / 'work/output/cleanup/2026-12-27/plan.json'
REPORT = ROOT / 'work/ui/project_cleanup_2026-12-27.json'


def reason(name):
    parts = name.split('/')
    suffix = Path(name).suffix.lower()
    if '__pycache__' in parts and suffix in {'.pyc', '.pyo'}:
        return 'Python bytecode cache'
    if name == 'grep.exe.stackdump':
        return 'Old crash dump'
    if name.startswith('work/output/releases/') and any(p.startswith('.release-build-') for p in parts):
        return 'Abandoned release verification staging'
    if suffix in RECORD_SUFFIXES:
        return None
    if name.startswith('work/output/builds/') and parts[3] not in KEEP_PS3:
        return 'Superseded PS3 build binaries'
    if name.startswith('work/output/scratch/'):
        return 'Superseded experiments and test images'
    if name.startswith(('work/output/game-ui-0.1.1-vwf/', 'work/tengoku/game-ui-0.1.0/')):
        return 'Obsolete full-game UI staging copies'
    if name.startswith('work/tengoku/cache/'):
        return 'Regenerable PS3 archive-member cache'
    if name.startswith('work/output/releases/0.5.60/'):
        if name.startswith('work/output/releases/0.5.60/artifacts/'):
            return 'Obsolete pre-Automatic 0.5.60 delivery copy'
        return None
    if name.startswith('work/output/releases/') and parts[3] not in KEEP_RELEASES:
        return 'Superseded release payloads; metadata retained'
    if name.startswith(('work/output/vita/packages/', 'work/output/vita/direct-xdelta/')):
        return 'Regenerable complete Vita packages and obsolete direct delta'
    if name.startswith('work/output/vita/builds/') and parts[4] not in {'0.1.1', '0.1.4'}:
        return 'Superseded Vita build components'
    if name.startswith('work/output/vita/hardware/') and parts[4] != '0.1.4':
        return 'Superseded Vita hardware staging'
    if name.startswith('work/output/vita/releases/') and parts[4] != '0.1.4':
        return 'Superseded Vita release payloads'
    if name.startswith('work/vita/runtime-20261120/engine/portable/fs/ux0/app/PCSG00494/'):
        return 'Obsolete installed game copy in project test runtime'
    return None


def tracked():
    return set(subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf8').split('\0'))


def checked_path(relative, checked_dirs):
    parts = relative.split('/')
    if any(p in ('', '.', '..', '.git') or ':' in p or '\\' in p for p in parts):
        raise ValueError('Unsafe relative cleanup path')
    path = ROOT.joinpath(*parts)
    for item in path.parents:
        if item == ROOT:
            break
        if item in checked_dirs:
            continue
        stat = item.lstat()
        if getattr(stat, 'st_file_attributes', 0) & 0x400 or filemode.S_ISLNK(stat.st_mode):
            raise ValueError('Cleanup does not follow reparse points')
        if ROOT.resolve() not in item.resolve(strict=True).parents:
            raise ValueError('Cleanup directory escapes the workspace')
        checked_dirs.add(item)
    stat = path.lstat()
    if getattr(stat, 'st_file_attributes', 0) & 0x400 or filemode.S_ISLNK(stat.st_mode):
        raise ValueError('Cleanup does not follow reparse points')
    return path, stat


def plan(inventory):
    data = json.loads(Path(inventory).read_text('utf8'))
    if Path(data['root']).resolve() != ROOT.resolve() or data['skipped']:
        raise ValueError('Unexpected inventory root or reparse points')
    versioned = tracked()
    candidates = []
    for row in data['files']:
        why = reason(row['path'])
        if not why or row['path'] in versioned:
            continue
        path = ROOT / row['path']
        stat = path.stat()
        if stat.st_size != row['bytes']:
            raise ValueError('File changed since inventory: ' + row['path'])
        candidates.append(dict(row, reason=why, mtime_ns=stat.st_mtime_ns))
        if len(candidates) % 10000 == 0:
            print('Reviewed', len(candidates), 'generated files', flush=True)
    groups = collections.Counter()
    for row in candidates:
        groups[row['reason']] += row['bytes']
    result = dict(schema=1, root=str(ROOT), date='2026-12-27',
                  baseline_non_git_bytes=sum(r['bytes'] for r in data['files']),
                  files=candidates, bytes=sum(r['bytes'] for r in candidates),
                  categories=dict(groups), tracked_files_excluded=True,
                  retains=['Authored source, translations, glossary, screenshots and Git history',
                           'Original PS3 and Vita inputs, local credentials and decrypted source',
                           'PS3 current/parent builds and Vita 0.1.1/0.1.4 components',
                           'PS3 0.5.60 Automatic and 0.5.62 delivery packages',
                           'Independent 0.5.49 DLC delivery',
                           'Vita 0.1.4 delivery and both PS3 hardware-test ISOs',
                           'Historical JSON/log/image evidence and emulator saves'])
    for why, size in groups.most_common():
        print(f'{size / 1024**3:8.3f} GiB  {why}')
    print(f'Total: {len(candidates)} files, {result["bytes"] / 1024**3:.3f} GiB')
    for why in groups:
        sample = next(r for r in candidates if r['reason'] == why)
        print('Example:', why, '->', sample['path'])
    write_json(PLAN, result)
    print('DRY RUN: plan saved; no files removed.')


def apply():
    if REPORT.exists():
        raise ValueError('Cleanup report already exists')
    data = json.loads(PLAN.read_text('utf8'))
    if Path(data['root']).resolve() != ROOT.resolve():
        raise ValueError('Unexpected cleanup root')
    versioned = tracked()
    directories = set()
    checked_dirs = set()
    # Check every selected file before deleting the first one.
    for index, row in enumerate(data['files'], 1):
        if row['path'] in versioned or reason(row['path']) != row['reason']:
            raise ValueError('Cleanup policy or tracked files changed')
        path, stat = checked_path(row['path'], checked_dirs)
        if (stat.st_size, stat.st_mtime_ns) != (row['bytes'], row['mtime_ns']):
            raise ValueError('Cleanup input changed: ' + row['path'])
        directories.update(p for p in path.parents if p != ROOT and ROOT in p.parents)
        if index % 10000 == 0:
            print('Preflight checked', index, 'planned paths', flush=True)
    removed, size = 0, 0
    for row in data['files']:
        (ROOT / row['path']).unlink()
        removed += 1
        size += row['bytes']
        if removed % 1000 == 0:
            print('Removed', removed, 'planned generated files', flush=True)
    empty = 0
    for folder in sorted(directories, key=lambda p: -len(p.parts)):
        try:
            folder.rmdir()
        except OSError:
            continue
        empty += 1
    write_json(REPORT, dict(schema=1, date=data['date'], files_removed=removed,
        bytes_removed=size, categories=data['categories'], empty_directories_removed=empty,
        baseline_non_git_bytes=data['baseline_non_git_bytes'],
        remaining_baseline_non_git_bytes=data['baseline_non_git_bytes']-size,
        plan=str(PLAN.relative_to(ROOT)), plan_sha256=hashlib.sha256(PLAN.read_bytes()).hexdigest(),
        retains=data['retains'], tracked_files_deleted=0, external_files_changed=False,
        release_created=False))
    print(f'Completed: {removed} files, {size / 1024**3:.3f} GiB removed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inventory')
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    if args.apply:
        apply()
    elif args.inventory:
        plan(args.inventory)
    else:
        parser.error('Supply --inventory for a dry run, or --apply for the reviewed plan')


if __name__ == '__main__':
    main()
