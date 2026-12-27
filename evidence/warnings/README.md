# Replaying the filtered warning views

Each JSON file is a top-level array. Five Rheinland arrays preserve the six cells of each warning row. The SÜD array has one string per indexed line, including blank lines. Preserve array order, duplicates and blank strings when reading. A blank can also represent suppressed content. Each row or line supplies a single search unit.

```python
import html, json, re
from pathlib import Path

def units(path):
    for item in json.loads(Path(path).read_text(encoding="utf-8")):
        text = item if isinstance(item, str) else " ".join(item)
        yield re.sub("[^A-Z0-9]", "", html.unescape(text).upper())

def positions(path, normalized_term):
    return [i for i, unit in enumerate(units(path), 1) if normalized_term in unit]
```

Searches match within a unit. One-based positions reproduce the screen. The input snapshots have six original SHA-256 values. The released arrays have their own digests. The English Rheinland tables are identical to one another after filtering, as are the German and Chinese-interface tables. Their origins remain separate.

## Transformations

* Parse one complete embedded table from each current Rheinland page and the full HTML table from the legacy page using the historical parser. No markup, scripts or forms enter the arrays.
* Keep all six cells. In the third cell, preserve an organization name with a recognized business marker if it has no address indicators. Reduce other values to recognized regional names and explicit missing-data labels. Apply that regional filter to every fourth cell. Replace two explicit website fragments in legacy remarks with an ellipsis.
* For SÜD, read the 6,637 strings by integer index. The source is indexed text. Preserve zero-based line 100, lines 105–106 and lines 107–6396, replacing other site navigation with empty strings. The table contains 2,780 field separators across 695 five-field entries. The fourth field combines a holder and address. Apply the organization filter to its first segment and the regional filter to subsequent segments. This suppresses the telephone and related contact lines from the contact field. Keep the public corporate names needed for the K3 comparison.
* Regional matches use a fixed list of province-level names, preserving original case. For example, a search for FUJI can hit Fujian. Such a match does not establish a connection to a product. Explicit absence labels such as N/A or Unknown Causer retain their meaning.

## Validation

[Recorded search positions](lookups.csv) · [Original source URLs and times](../../data/warning-views.csv) · [Offline checker](../../tools/check_evidence.py)

Run `python3 tools/check_evidence.py` from the repository root. The checker recomputes all positions in the released files and compares them with the saved observations.

Across 7,693 units we compared complete one-based hit positions in original and released views. All 3,493 ordered checks agreed.

| Check | Comparisons |
| --- | ---: |
| 494 distinct screen terms across six views | 2,964 |
| 124 historical number keys against the corresponding issuer views | 244 |
| 124 historical short probes against the corresponding issuer views | 244 |
| N1–N5 and K1–K3 number probes | 28 |
| Two known present probes per view | 12 |
| K3 name check, positions 5917 and 5930 | 1 |

These tests validate the published probes. They do not guarantee identical results for new searches, especially names, locations or site navigation. Original HTML hashes cannot be verified from a filtered array alone.
