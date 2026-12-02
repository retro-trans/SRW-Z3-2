"""Read-only, bounded sources for both native Scenario Chart synopsis tables.

``source_records()`` returns 220 source-ordered dictionaries. Each includes
``id``, ``jp`` (decoded source), ``raw`` (CP932 bytes without padding), hashes,
record geometry, chapter/stage/title bindings, and an 80-row batch assignment.
Japanese prose is read from the ignored pristine extraction, never stored here.
``catalog()`` removes source prose/bytes and returns JSON-safe English metadata.
This module does not modify archives, translations, executable code or files.
"""
from collections import Counter, defaultdict
from functools import lru_cache
import json
import re
import struct

from tools.common import ROOT, sha256
from tools.cpk import CPK
from tools.pipeline import config, verified_source

ARCHIVE = '/PS3_GAME/USRDIR/DATA/KURODATA/KDATAPS3.CPK'
DEST = ROOT / 'work/ui/chart_summary_catalog.json'
STAGE_TABLE = 0xA1F984
TITLE_TABLES = {'jigoku': 0xA1F1D8, 'tengoku': 0xA1F6EC}
CHAPTERS = (
    (4, 'jigoku', 'Jigoku-hen', 108,
     '499ea9099e0dbd62e2dc0a0164d463219cc1390a2cfbdb36fcf87d2d4f98c4f8'),
    (5, 'tengoku', 'Tengoku-hen', 112,
     '27f7384c6deb72af85628fcdf931fa371ce6815862604722ed6c349bd87f53e4'),
)


@lru_cache(None)
def stage_bindings():
    """Summary key -> every matching native stage row, including a/b/c/d parts."""
    from tools import ui_hook as H, eboot_text as E, library_build as L
    elf = H.PREPARED.read_bytes()
    read = H._reader(elf, H._headers(elf)[2])
    translations, resolver = E.load()['strings'], E.resolver()
    result = defaultdict(list)
    for index in range(375):
        raw = read(STAGE_TABLE + index * 52, 52)
        pointer = struct.unpack_from('>I', raw, 4)[0]
        stage = read(pointer, 32).split(b'\0')[0].decode('ascii')
        match = re.match(r'^[02][0-9]{3}', stage)
        if not match:
            continue
        key = match.group()
        tid = struct.unpack_from('>H', raw, 24)[0]
        title, title_pointer, title_hash = None, None, None
        if tid != 0xFFFF:
            chapter = 'jigoku' if key.startswith('0') else 'tengoku'
            title_pointer = struct.unpack('>I', read(TITLE_TABLES[chapter] + tid * 4, 4))[0]
            source = read(title_pointer, 256).split(b'\0')[0]
            original = source.decode('utf8')
            if original not in translations or not translations[original].get('en'):
                raise ValueError('Missing existing English stage title: ' + stage)
            title = E.unshow(L.expand(translations[original]['en'], resolver))
            title_hash = sha256(source)
        result[key].append(dict(
            stage_table_index=index, stage=stage,
            episode_number=struct.unpack_from('>h', raw, 14)[0],
            title_id=None if tid == 0xFFFF else tid, title_en=title,
            title_source_va=title_pointer, title_source_utf8_sha256=title_hash,
            stage_record_sha256=sha256(raw)))
    return dict(result)


def parse_member(data, member_id, chapter, bindings=None):
    """Parse one table; text searches never cross its absolute next-record bound."""
    bindings = stage_bindings() if bindings is None else bindings
    position, seen, rows = 0, set(), []
    while True:
        if position in seen or position % 32 or position + 16 > len(data):
            raise ValueError('Invalid/cyclic chart record offset')
        seen.add(position)
        key = data[position:position + 4].decode('ascii')
        if not re.fullmatch(r'[0-9]{4}', key):
            raise ValueError('Invalid chart stage key')
        reserved, next_offset, flags = struct.unpack_from('>III', data, position + 4)
        if reserved != 0 or flags != 0xFFFFFFFF:
            raise ValueError('Pristine chart header fields changed')
        end = next_offset or len(data)
        if not position + 16 < end <= len(data) or end % 32:
            raise ValueError('Invalid chart record boundary')
        payload = data[position + 16:end]
        nul = payload.find(b'\0')
        raw = payload[:nul] if nul >= 0 else payload
        if nul >= 0 and any(payload[nul + 1:]):
            raise ValueError('Nonzero bytes after bounded chart terminator')
        text = raw.decode('cp932')
        bound = bindings.get(key)
        if not bound or len({r['title_en'] for r in bound}) != 1:
            raise ValueError('Missing/ambiguous stage binding: ' + key)
        rows.append(dict(
            id=f'chart:{member_id}:{key}', chapter=chapter, member_id=member_id,
            ordinal=len(rows), stage_key=key,
            kind='route_choice' if all(r['title_id'] is None for r in bound) else 'story_summary',
            record_offset=position, record_size=end - position,
            record_sha256=sha256(data[position:end]),
            header_sha256=sha256(data[position:position + 16]),
            reserved_u32=reserved, next_record_offset=next_offset, flags_u32=flags,
            text_offset=position + 16, text_bytes=len(raw),
            source_sha256=sha256(raw), source_utf8_sha256=sha256(text.encode('utf8')),
            source_lines=text.count('\n') + 1, source_characters=len(text),
            source_nul_terminated=nul >= 0,
            padding_bytes=len(payload) - len(raw) - (1 if nul >= 0 else 0),
            title_en=bound[0]['title_en'], stage_bindings=bound,
            jp=text, raw=raw))
        if not next_offset:
            return rows
        position = next_offset


def source_records(settings=None):
    """All original summaries, member 4 then 5, globally sliced into 80/80/60."""
    settings = settings or config(ROOT / 'config/tengoku.json')
    rows = []
    with CPK(verified_source(settings, ARCHIVE)) as archive:
        for member, chapter, _label, expected, digest in CHAPTERS:
            entry, = [e for e in archive.files if e['id'] == member]
            data = archive.read(entry)
            if sha256(data) != digest:
                raise ValueError('Pristine chart table changed: ' + str(member))
            parsed = parse_member(data, member, chapter)
            if len(parsed) != expected:
                raise ValueError('Chart record count changed')
            rows.extend(parsed)
    for ordinal, row in enumerate(rows):
        row.update(global_ordinal=ordinal, batch=f'chart_{ordinal // 80:02d}',
                   batch_row=ordinal % 80)
    if len(rows) != 220 or len({r['id'] for r in rows}) != 220:
        raise ValueError('Incomplete or duplicate chart identities')
    return rows


def catalog(settings=None):
    """Complete source/coverage metadata with English titles and no Japanese prose."""
    from tools import eboot_text as E, ui_catalog as U, ui_hook as H
    settings = settings or config(ROOT / 'config/tengoku.json')
    source = verified_source(settings, ARCHIVE)
    rows = source_records(settings)
    current, expanded = E.load()['strings'], U.translations()
    records = []
    for row in rows:
        item = {k: v for k, v in row.items() if k not in ('jp', 'raw')}
        item['existing_summary_english'] = dict(
            eboot_dictionary=bool(current.get(row['jp'], {}).get('en')),
            expanded_ui=bool(expanded.get(row['source_utf8_sha256'][:20], {}).get('en')))
        records.append(item)
    hashes = defaultdict(list)
    for row in records:
        hashes[row['source_sha256']].append(row['id'])
    duplicates = [ids for ids in hashes.values() if len(ids) > 1]
    chapters = []
    with CPK(source) as archive:
        for member, chapter, label, _count, digest in CHAPTERS:
            subset = [r for r in records if r['member_id'] == member]
            entry, = [e for e in archive.files if e['id'] == member]
            chapters.append(dict(
                chapter=chapter, label=label, member_id=member,
                source_member_sha256=digest, source_member_bytes=len(archive.read(entry)),
                records=len(subset), story_summaries=sum(r['kind'] == 'story_summary' for r in subset),
                route_choices=sum(r['kind'] == 'route_choice' for r in subset),
                stage_variants=sum(len(r['stage_bindings']) for r in subset),
                source_text_bytes=sum(r['text_bytes'] for r in subset),
                records_without_nul=[r['stage_key'] for r in subset if not r['source_nul_terminated']],
                first_stage_key=subset[0]['stage_key'], last_stage_key=subset[-1]['stage_key'],
                existing_summary_english=sum(any(r['existing_summary_english'].values()) for r in subset)))
    batches = []
    for start in range(0, len(records), 80):
        subset = records[start:start + 80]
        batches.append(dict(id=subset[0]['batch'], rows=len(subset),
                            chapters=dict(Counter(r['chapter'] for r in subset)),
                            first_id=subset[0]['id'], last_id=subset[-1]['id']))
    result = dict(
        schema=1, catalog_date='2026-12-02',
        scope='All Scenario Chart synopsis records in both chapter tables, including route choices and stage variants.',
        archive=ARCHIVE, source_archive_sha256=sha256(source.read_bytes()),
        source_archive_bytes=source.stat().st_size, source_stage_elf_sha256=sha256(H.PREPARED.read_bytes()),
        runtime_verified=False,
        format=dict(byte_order='big', encoding='cp932', header_bytes=16, alignment_bytes=32,
                    stage_key_offset=0, stage_key_bytes=4, reserved_u32_offset=4,
                    next_record_absolute_offset_field=8, flags_u32_offset=12,
                    text_offset_relative=16, final_next_offset=0,
                    text_rule='Bound by next_record_offset, or member end for the last record. Read through the first NUL inside that bound; if none exists, use the entire bounded payload. Never search beyond the record.',
                    rebuild_rule='Preserve IDs, reserved fields, flags and order. Expand/relocate text with explicit NULs, align records to 32 bytes and rewrite absolute next offsets. Preserve other CPK members.'),
        stage_binding=dict(stage_table_va=STAGE_TABLE, stage_record_bytes=52, stage_records=375,
                           stage_name_pointer_offset=4, episode_number_signed_i16_offset=14,
                           title_id_u16_offset=24, no_title_id=65535,
                           title_pointer_tables_va=TITLE_TABLES,
                           rule='Match the first four ASCII digits of each native stage name; letter-suffixed stage parts share that summary.'),
        counts=dict(records=len(records), story_summaries=sum(c['story_summaries'] for c in chapters),
                    route_choices=sum(c['route_choices'] for c in chapters),
                    unique_source_summaries=len(hashes), duplicate_source_summary_groups=len(duplicates),
                    stage_variant_bindings=sum(c['stage_variants'] for c in chapters),
                    missing_stage_bindings=0,
                    existing_summary_english=sum(any(r['existing_summary_english'].values()) for r in records),
                    meaning_reviewed=0),
        chapters=chapters, batches=batches, duplicate_source_summary_groups=duplicates,
        notes=['Source/coverage inventory only: meaning review and live validation remain pending.',
               'English stage titles exist for all 206 story records; 14 native route-choice records have no title ID.',
               'Chart artwork and stage-title translations do not translate these synopsis bodies.',
               'Japanese prose remains in the ignored original extraction; this catalog contains hashes, geometry and English bindings.',
               'Translate and review the three globally source-ordered batches of 80, 80 and 60 rows, reading neighboring summaries and relevant story context.',
               'Preserve current glossary choices, including Absolute Defense System, Psycho-Frame, the Rei Ayanami distinction, and separate Psyco Waves.'],
        records=records)
    if re.search(r'[\u3040-\u30ff\u3400-\u9fff]', json.dumps(result, ensure_ascii=False)):
        raise ValueError('Japanese prose leaked into metadata catalog')
    return result


if __name__ == '__main__':
    report = catalog()
    print(json.dumps(dict(counts=report['counts'], chapters=report['chapters'],
                          batches=report['batches']), indent=2))
    print('DRY RUN: read-only; no files written.')
