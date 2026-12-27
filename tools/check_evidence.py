#!/usr/bin/env python3
"""Verify the offline evidence, commercial case links and warning searches."""
from collections import Counter, defaultdict
import csv
from hashlib import sha256
import html
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

if __package__:
    from . import screen, check_registry
else:
    import screen
    import check_registry

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'evidence'
DATA = ROOT / 'data'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def digest(path):
    checksum = sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            checksum.update(chunk)
    return checksum.hexdigest()


def verify_file(folder, row):
    path = folder / row['file']
    require(not path.is_symlink() and path.resolve().is_relative_to(folder.resolve()), path)
    require(path.is_file() and path.stat().st_size == int(row['bytes']) > 0, path)
    require(re.fullmatch('[a-f0-9]{64}', row['source_sha256']), path)
    require(digest(path) == row['saved_sha256'], f'Changed file {path}')
    same = row['source_sha256'] == row['saved_sha256']
    require(same == (row['format'] in {'original', 'transcription'}), f'Wrong format for {path}')
    require(same or row['note'], f'Undocumented extract {path}')


def verify_manifest():
    records = read(ARCHIVE / 'manifest.csv')
    by_hash = {r['source_sha256']: r for r in records}
    files = {r['file'] for r in records}
    require(len(records) == len(files) == len(by_hash) == 1414, 'Source or filename duplicates')
    expected = {'original': 307, 'flattened PDF': 15, 'page extract': 5, 'field extract': 1,
                'web extract': 1078, 'transcription': 2, 'warning rows': 6}
    require(Counter(r['format'] for r in records) == expected, 'Archive formats')
    for r in records:
        verify_file(ARCHIVE, r)
    actual = {p.relative_to(ARCHIVE).as_posix() for p in ARCHIVE.rglob('*')
              if p.is_file() and p.suffix.lower() in {'.pdf', '.jpg', '.png', '.webp', '.txt', '.json'}}
    require(actual == files, 'Archive files outside manifest or missing files')
    index = read(ARCHIVE / 'index.csv')
    require(len(index) == 1684 and {r['source_sha256'] for r in index} == set(by_hash),
            'Missing or extra source receipts')
    for r in index:
        require(r['file'] == by_hash[r['source_sha256']]['file'], r['file'])
        u = urlsplit(r['url'])
        require(u.scheme == 'https' and u.hostname and not u.username and r['captured_utc'], r['file'])
    for path in DATA.glob('*.csv'):
        for row in read(path):
            for key, value in row.items():
                if key.endswith('sha256') and key != 'saved_sha256' and value:
                    require(value in by_hash, f'Unarchived source in {path.name} / {key}')
    for r in read(DATA / 'reuse-sources.csv'):
        for side in ('first', 'second'):
            match = by_hash[r[side + '_sha256']]
            require(r[side] == 'evidence/' + match['file'] and match['format'] == 'original', r['pair'])
    return by_hash


def normalize(text):
    return re.sub('[^A-Z0-9]', '', html.unescape(text).upper())


def positions(units, term):
    return ' '.join(str(i) for i, unit in enumerate(units, 1) if term in unit)


def replay_lookups(manifest):
    units, issuers = {}, defaultdict(set)
    for r in read(DATA / 'warning-views.csv'):
        view = r['view']
        issuers[r['issuer']].add(view)
        file = manifest[r['sha256']]['file']
        require(file == 'warnings/' + view + '.json', view)
        rows = json.loads((ARCHIVE / file).read_text(encoding='utf-8'))
        require(len(rows) == int(r['units']), view)
        if r['issuer'] == 'SUD':
            require(all(isinstance(x, str) for x in rows), view)
        else:
            require(all(isinstance(x, list) and len(x) == 6 for x in rows), view)
        units[view] = [normalize(x if isinstance(x, str) else ' '.join(x)) for x in rows]
    require(len(units) == 6 and sum(map(len, units.values())) == 7693, 'Warning views')
    probes = read(ARCHIVE / 'warnings' / 'lookups.csv')
    counts = Counter(r['group'] for r in probes)
    require(counts == {'screen': 2964, 'historical_number_key': 244, 'historical_probe': 244,
                       'early_controls': 28, 'positive_control': 12, 'context': 1}, 'Lookup coverage')
    seen, commercial = set(), defaultdict(set)
    hits = defaultdict(set)
    for r in probes:
        group, ref, view, term = (r[k] for k in ('group', 'ref', 'view', 'term'))
        require(term and normalize(term) == term, term)
        key = group, ref, view, term
        require(key not in seen, key)
        seen.add(key)
        result = positions(units[view], term)
        require(result == r['positions'], f'Search result changed for {key}')
        if group == 'screen':
            commercial[term].add(view)
        if group == 'positive_control':
            require(result, key)
        if result:
            hits[group, ref].add(view)
    require(len(commercial) == 494 and all(v == units.keys() for v in commercial.values()),
            'Screen terms and views')
    for r in read(DATA / 'authority-notices.csv'):
        for view in issuers[r['issuer']]:
            require(('early_controls', r['case'], view, r['probe']) in seen, r['case'])
    totals = Counter()
    for r in read(DATA / 'historical-references.csv'):
        ref, issuer = r['family_id'], r['issuer']
        for field in ('number_key', 'probe'):
            for view in issuers[issuer]:
                require(('historical_' + field, ref, view, r[field]) in seen, ref)
            column = 'key_hit_views' if field == 'number_key' else 'probe_hit_views'
            require(hits['historical_' + field, ref] == set(filter(None, r[column].split(','))), ref)
        result = ('key_hit' if hits['historical_number_key', ref] else
                  'fragment_only' if hits['historical_probe', ref] else 'no_fragment_hit')
        require(result == r['warning_result'], ref)
        totals[issuer, result] += 1
    require(totals == {('Rheinland', 'key_hit'): 1, ('Rheinland', 'no_fragment_hit'): 29,
                       ('SUD', 'key_hit'): 87, ('SUD', 'fragment_only'): 2,
                       ('SUD', 'no_fragment_hit'): 5}, totals)
    return len(probes)


def verify_registry(manifest):
    _, ranked = check_registry.review()
    exact = {}
    for r in read(DATA / 'registry-checks.csv'):
        text = (ARCHIVE / manifest[r['sha256']]['file']).read_text(encoding='utf-8')
        if r['record_match'] == 'no_record_returned':
            require('found 0 results.' in text, r['family_id'])
        else:
            require('Certificate No. ' + r['displayed_reference'] in text, r['family_id'])
            require(r['record_status'].title() + ' Certificate' in text, r['family_id'])
    for key, r in ranked.items():
        if r['record_match'] == 'same_reference':
            exact[key] = r['record_status']
    require(exact == {'H043': 'valid', 'H057': 'invalid', 'H095': 'invalid', 'H098': 'valid',
                      'H099': 'invalid', 'H100': 'valid', 'H111': 'invalid'}, exact)
    history = (ARCHIVE / 'history.md').read_text(encoding='utf-8')
    historical_rows = {r[2:6]: r for r in history.splitlines() if re.match(r'^\| H\d{3} \|', r)}
    require(len(historical_rows) == 124, 'Historical reference table')
    for r in read(DATA / 'historical-references.csv'):
        line = historical_rows[r['family_id']]
        require(manifest[r['sha256']]['file'] in line and r['reference'] in line, r['family_id'])
        if r['family_id'] in ranked:
            require(manifest[ranked[r['family_id']]['sha256']]['file'] in line, r['family_id'])
    return len(exact)


def verify_page_links(manifest, sample, dossiers):
    joins = read(ARCHIVE / 'page-links.csv')
    expected = {(k, r['source_sha256']) for r in sample for k in r['cases'].split()}
    require({(r['case'], r['page_sha256']) for r in joins} == expected, 'Case and page links')
    require(len(joins) == len({tuple(r.values()) for r in joins}) == 414, 'Duplicate page evidence')
    for r in joins:
        key, page = r['case'], r['page_sha256']
        text = (ARCHIVE / manifest[page]['file']).read_text(encoding='utf-8')
        if r['basis'] == 'page text':
            require(key == 'T19' and r['reference'] == 'AM 50257603 0001' and r['reference'] in text, page)
            require(not r['document_sha256'], page)
        else:
            h = r['document_sha256']
            require(r['basis'] == 'filename in page source' and not r['reference'], key)
            require(h in manifest and re.search(r'^' + h[:16] + r'  \S', text, re.M), page)
            require('../../' + manifest[h]['file'] in dossiers[key], (key, h))
    fields = read(DATA / 'case-references.csv')
    require({r['case'] for r in fields} == set(dossiers) and len(fields) == 34, 'Transcription coverage')
    for field in fields:
        for column in ('reference', 'location', 'report_model_or_date'):
            require(field[column] and field[column] in dossiers[field['case']], field)
    return len(joins)


def verify_cases(manifest):
    evaluation = screen.evaluate()
    expected = {k: v for k, v in evaluation['pages_by_case'].items() if v}
    sample = read(ARCHIVE / 'pages.csv')
    require(len(sample) == len({r['url'] for r in sample}) == 258, 'Commercial page count')
    pages, tiers = Counter(), defaultdict(set)
    dossiers = {k: (ARCHIVE / 'cases' / k / 'README.md').read_text(encoding='utf-8') for k in expected}
    for r in sample:
        require(r['file'] == manifest[r['source_sha256']]['file'], r['file'])
        for key in r['cases'].split():
            pages[key] += 1
            require('../../' + r['file'] in dossiers[key], (key, r['file']))
            tiers[evaluation['review'][key]['tier']].add(r['url'])
    require(pages == expected and sum(pages.values()) == 318, pages)
    verify_page_links(manifest, sample, dossiers)
    require({k: len(v) for k, v in tiers.items()} == {'Likely fraud': 80, 'Suspicious': 180}, 'Tiers')
    require(len(set.intersection(*tiers.values())) == 2, 'Tier overlap')
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    lines = [s for s in readme.splitlines() if re.match(r'^\| T\d\d · ', s)]
    table = {s[2:5]: s for s in lines}
    require(len(lines) == 27 and table.keys() == pages.keys(), 'README coverage')
    for key, s in table.items():
        fields = s.strip('| ').split(' | ')
        require(len(fields) == 5 and fields[1] == evaluation['review'][key]['tier']
                and int(fields[2]) == pages[key] and fields[3], key)
        require(f'(evidence/cases/{key}/README.md)' in s, key)
    sources = read(DATA / 'case-sources.csv')
    require(len({r['source'] for r in sources}) == len(sources) == 80, 'Principal source count')
    require({r['case'] for r in sources} == set(table), 'Principal source coverage')
    for r in sources:
        key, name = r['case'], r['source']
        m = manifest[r['source_sha256']]
        require(r['file'] == 'evidence/' + m['file'] and Path(r['file']).stem == name, name)
        require(m['format'] == r['format'] and m['saved_sha256'] == r['saved_sha256'], name)
        require('(' + r['url'] + ')' in table[key] and r['url'] in dossiers[key], name)
        require('(' + Path(r['file']).name in dossiers[key] and r['where_to_look'], name)
    return len(table), len(sources), len(sample)


def main():
    manifest = verify_manifest()
    print(f"{len(manifest):,} archived files verified against their recorded sizes and SHA-256 values.")
    cases, sources, urls = verify_cases(manifest)
    print(f"{cases} commercial cases, {sources} principal sources and {urls} distinct page URLs.")
    n = replay_lookups(manifest)
    print(f"{n:,} warning searches reproduced. 124 historical groups, 34 without a fragment match.")
    print(f"{verify_registry(manifest)} full references among 29 register checks. 3 valid and 4 invalid.")


if __name__ == '__main__':
    main()
