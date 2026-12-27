#!/usr/bin/env python3
"""Compare warning search misses with historical regulator and product-register records."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from datetime import datetime
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import parse_qs, unquote, urlsplit

if __package__:
    from .check_history import number_key, read
else:
    from check_history import number_key, read

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
INDEX = ROOT / 'docs' / 'WARNING-SEARCH.md'
LEVELS = {'same_reference': 'Full', 'base_only': 'Base',
          'different_prefix': 'Other prefix', 'no_record_returned': 'No result'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.words = []
        self.hidden = False

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.hidden = True

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.hidden = False

    def handle_data(self, data):
        if not self.hidden:
            self.words.extend(data.split())


def verify_body(row, path):
    raw = path.read_bytes()
    label = row['family_id']
    require(len(raw) == int(row['bytes']) and hashlib.sha256(raw).hexdigest() == row['sha256'], label)
    page = Text()
    page.feed(raw.decode('utf-8', errors='replace'))
    text = ' '.join(page.words)
    if row['record_match'] == 'no_record_returned':
        require('found 0 results.' in text, label)
    else:
        status = {'valid': 'Valid Certificate', 'invalid': 'Invalid Certificate'}
        require(status[row['record_status']] in text, label)
        field = 'Certificate No. ' + row['displayed_reference']
        require(re.search(re.escape(field) + r' (?=[A-Za-z])', text), label)


def result(row, ref):
    """Classify a single query. A number-only notice never verifies a prefix or suffix."""
    require(row['query_type'] in ('numeric', 'full'), row)
    for field in ('url', 'resolved_url'):
        url = urlsplit(row[field])
        require(url.scheme == 'https' and url.netloc == 'www.certipedia.com', row[field])
    url = urlsplit(row['url'])
    query = parse_qs(url.query).get('q', [unquote(url.path.rsplit('/', 1)[-1])])[0]
    expected = ref['probe'] if row['query_type'] == 'numeric' else ref['number_key']
    require(expected == number_key(query), (row['family_id'], query))
    if not row['displayed_reference']:
        require(row['record_status'] == 'zero_results', row)
        return 'no_record_returned'
    require(row['record_status'] in ('valid', 'invalid'), row)
    shown = number_key(row['displayed_reference'])
    code = ref['number_key']
    if shown == code and not code.isdigit():
        return 'same_reference'
    require(ref['probe'] in shown and ref['probe'] in code, row)
    if (code.isdigit() and shown.endswith(code)) or (
            not code.isdigit() and code.startswith(shown) and shown.endswith(ref['probe'])):
        return 'base_only'
    require(re.match('[A-Z]+', code) and re.match('[A-Z]+', shown)
            and re.match('[A-Z]+', code)[0] != re.match('[A-Z]+', shown)[0], row)
    return 'different_prefix'


def review(folder=None, data=DATA):
    refs = {r['family_id']: r for r in read(data / 'historical-references.csv')
            if r['warning_result'] == 'no_fragment_hit'}
    rows = read(data / 'registry-checks.csv')
    groups = defaultdict(list)
    paths = {}
    if folder:
        sizes = {int(r['bytes']) for r in rows}
        for path in Path(folder).iterdir():
            if path.is_file() and path.stat().st_size in sizes:
                paths[hashlib.sha256(path.read_bytes()).hexdigest()] = path
    for r in rows:
        k = r['family_id']
        require(k in refs and refs[k]['issuer'] == 'Rheinland', k)
        require(re.fullmatch('[a-f0-9]{64}', r['sha256']) and int(r['bytes']) > 0, k)
        require(datetime.fromisoformat(r['captured_utc'].replace('Z','+00:00')).tzinfo is not None, k)
        require(result(r, refs[k]) == r['record_match'], k)
        require(all(a['query_type'] != r['query_type'] for a in groups[k]), k)
        groups[k].append(r)
        if folder:
            require(r['sha256'] in paths, 'Missing response for ' + k)
            verify_body(r, paths[r['sha256']])
    require(set(groups) == {k for k, v in refs.items() if v['issuer']=='Rheinland'}, 'query coverage')
    require(len(refs) == 34 and len(groups) == 29 and len(rows) == 37, 'grouping')
    ranked = {k: min(values, key=lambda x: list(LEVELS).index(x['record_match']))
              for k, values in groups.items()}
    for k, values in groups.items():
        if len(values) > 1:
            require(any(v['query_type']=='full' and v['record_match']=='no_record_returned'
                        for v in values), k)
    return refs, ranked

def build(refs, ranked):
    sources = read(DATA / 'historical-sources.csv')
    confirmation = {k for k, r in refs.items() if r['issuer_confirmation']}
    require(confirmation == {'H053','H054','H056'}, 'confirmations')
    direct = {r['family_id']:r['url'] for r in sources if r['authority']=='AEMPS'}
    def notice(k):
        return f"[{k}]({direct.get(k, refs[k]['url'])})"
    def entry(k):
        return f"[product record]({ranked[k]['resolved_url']})"
    counts = Counter(r['record_match'] for r in ranked.values())
    require(counts == {'same_reference':7, 'base_only':11, 'different_prefix':6, 'no_record_returned':5},
            'register results')
    extra = next(r['url'] for r in sources if r['family_id']=='H099' and r['notice_date']=='2020-03-25')
    lines = [
        '# What a warning search can miss',
        '',
        '**34 regulator-documented cases** had no matching number fragment in the searchable text '
        'checked for the corresponding issuer. They are a subset of the [124 historical groups](HISTORY.md). '
        'The number in a notice identifies the copy the regulator described. A genuine document may carry it too.',
        '',
        f"**Three notices explicitly report issuer confirmation** even though the number searches came up empty. "
        f"See {notice('H053')}, {notice('H054')} and {notice('H056')}. In H053 and H054, Spain’s agency says "
        'TÜV Rheinland told the German health authorities that the certificates were falsified. '
        'A public search miss cannot establish that the issuer was unaware.',
        '',
        '[Saved notices and register extracts](../evidence/history.md#no-matching-fragment) · '
        '[Replay the warning searches](../evidence/warnings/README.md)',
        '',
        '## Two ways to check the holder',
        '',
        f"- **H095** · The party named in the [notice]({refs['H095']['url']}) differs from the holder on "
        f"the [full register entry]({ranked['H095']['resolved_url']}). The notice establishes that the copy "
        'was falsified. The register supplies a separate holder comparison.',
        f"- **H099** · The [June notice]({refs['H099']['url']}) explicitly exempts one manufacturer from "
        f"its warning. That name matches the {entry('H099')}. The [March notice]({extra}) names another party. "
        'Rejecting every document with this number would erase the distinction.',
        '',
        'These two checks supplement the [31 comparisons](COMPARISONS.md). Neither is added to that count, '
        'which requires an authority to identify a specific original in the comparison itself.',
        '',
        '## Reading the table',
        '',
        'The first link in each row opens the regulator notice. The last column links to a separate '
        'Certipedia result for each of the 29 Rheinland groups. Seven matched the displayed full reference, '
        '11 matched only at base level, six returned other prefixes after a numeric search and five yielded '
        'no usable result. The five SÜD rows have no product-register check here.',
        '',
        'A **Full** result establishes only what reference the site displayed. **Base** includes one notice '
        'that supplies only digits. Other prefixes and empty results give no support for a match. '
        'A record can be invalid today and have been valid earlier. No current status settles authenticity.',
        '',
        '| Notice | Issuer on copy | Reference in notice | Product | Search fragment | Register |',
        '|---|---|---|---|---|---|',
    ]
    for k, r in refs.items():
        check = '—'
        if k in ranked:
            view = ranked[k]
            label = LEVELS[view['record_match']]
            if view['record_match'] == 'same_reference':
                label += ' · ' + view['record_status']
            check = f"[{label}]({view['resolved_url']})"
        name = 'SÜD' if r['issuer']=='SUD' else 'Rheinland'
        subject = r['product'].replace('|', r'\|')
        lines.append(f"| [{k}]({r['url']}) | {name} | `{r['reference']}` | {subject} | `{r['probe']}` | {check} |")
    lines += [
        '',
        '## How to reproduce it',
        '',
        'Run `python3 tools/check_history.py` for the full selection and `python3 tools/check_registry.py --check` '
        'to reproduce this index. The [37 register queries](../data/registry-checks.csv) retain the requested '
        'and final addresses, capture times and SHA-256 values. Eight full-reference misses had a separate '
        'numeric query. One digits-only notice used a numeric query alone.',
        '',
        'The seven full matches include three records marked valid and four marked invalid on 27 December 2026. '
        'Use `python3 tools/check_evidence.py` to verify the saved extracts. For byte checks on the original HTML, '
        'place matching responses in a flat directory and pass `--responses PATH`. The checker '
        'requires the recorded hashes, displayed numbers or zero-result messages, and status wording. It cannot '
        'decide whether a specific image is authentic. The [warning lookup](HISTORY.md) separately covers '
        'text in six overlapping views saved on 27 December 2026. Images, split identifiers and omitted fields '
        'can all defeat text searches. The targeted sample cannot estimate warning-list coverage.',
        '',
        '[Back to the results](../README.md) · [Earlier five cases](AUTHORITY-NOTICES.md) · [Source index](../data/historical-sources.csv)',
    ]
    return '\n'.join(lines) + '\n'


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--responses', type=Path, help='optional directory of saved Certipedia responses')
    parser.add_argument('--check', action='store_true', help='compare index with the published file')
    options = parser.parse_args()
    rendered = build(*review(options.responses))
    if options.check:
        require(INDEX.read_text(encoding='utf-8') == rendered, 'Index differs from source data')
        print('34 regulator groups, 29 register checks and 37 queries agree with the index.')
        if options.responses:
            print('Verified all response files and displayed results.')
    else:
        print(rendered, end='')
