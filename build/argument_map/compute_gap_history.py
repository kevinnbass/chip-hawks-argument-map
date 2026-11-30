"""America's AI computing as a multiple of China's, quarter by quarter, two measures (Nov 29, 2026; asked for: data further back, and
the tally's early points shown, shaded, as not like for like).

1. This project's chip tally (research/compute_tally_20261117/data/numbers.json, tot.us / tot.cn, central): arrivals since Jan 2022 only,
   no Chinese-made chips for China in Epoch's record before 2024 Q1, so the points before the end of 2024 are NOT like for like (s05).
   The build must reproduce the four values the verdict prints (s04): 4.3 end 2023, 4.2 end 2024, 5.7 end 2025, 7.3 June 2026.
2. Epoch AI's GPU-clusters data (saved page adj-argmap-13, the public CSV; description adj-smugglec-141): 16-bit OP/s (Max OP/s where
   that is empty) of clusters operational by the date, a phase dropped once the phase that supersedes it is operational; US / China.
   Computed two ways (state at a date; running sum of events) and asserted equal. Sensitivity: 'Confirmed' rows only, printed beside.
   Epoch: the data cover "an estimated 10-20% of existing global aggregate GPU cluster performance as of March 2025"; China's rows are
   anonymised and rounded to one significant figure; the dataset is deprecated (newest operational date 2025-07-22).

Run: python3 -I research/who_is_right_20261126/figures/argument_map/compute_gap_history.py   (prints the table; writes gap_history.tsv)
"""
import csv, io, json, datetime as dt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PUB = HERE / 'public_inputs'      # inside the public repository: copies of the two files
CSV = PUB / 'gpu_clusters.csv' if PUB.is_dir() else HERE.parents[3] / 'research/primary/adj-argmap-13/body.bin'
TALLY = PUB / 'tally_numbers.json' if PUB.is_dir() else HERE.parents[3] / 'research/compute_tally_20261117/data/numbers.json'
US, CN = 'United States of America', 'China'


def day(s):
    s = (s or '').strip()
    for f in ('%Y-%m-%d', '%Y-%m', '%Y'):
        try: return dt.datetime.strptime(s, f).date()
        except ValueError: pass
    return None


def clusters():
    rd = list(csv.DictReader(io.StringIO(CSV.read_text(encoding='utf-8', errors='replace'))))
    perf = lambda r: float(r['16-bit OP/s'] or r['Max OP/s']) if (r['16-bit OP/s'] or r['Max OP/s']) else None
    named = {r['Name']: r for r in rd if r['Name'] != 'Anonymized Chinese System'}
    succ = lambda r: day(named[r['Superseded by'].strip()]['First Operational Date']) if r['Superseded by'].strip() in named else None

    def way1(D, keep=lambda r: True):
        t = {}
        for r in rd:
            d, p = day(r['First Operational Date']), perf(r)
            if not keep(r) or not d or d > D or p is None: continue
            s = succ(r)
            if s and s <= D: continue
            t[r['Country']] = t.get(r['Country'], 0) + p
        return t
    ev = []
    for r in rd:
        d, p = day(r['First Operational Date']), perf(r)
        if not d or p is None: continue
        ev.append((d, r['Country'], p))
        s = succ(r)
        if s: ev.append((max(s, d), r['Country'], -p))
    ev.sort(key=lambda e: e[0])

    def way2(D):
        t = {}
        for d, c, p in ev:
            if d > D: break
            t[c] = t.get(c, 0) + p
        return t
    return way1, way2


def found_by_year():
    """Clusters the file holds, by country and the year each first became operational (what was found, not what exists)."""
    rd = list(csv.DictReader(io.StringIO(CSV.read_text(encoding='utf-8', errors='replace'))))
    out = {}
    for r in rd:
        d = day(r['First Operational Date'])
        if d and r['Country'] in (US, CN): out[(r['Country'], d.year)] = out.get((r['Country'], d.year), 0) + 1
    return out


def quarter_ends(y0, q0, y1, q1):
    out, y, q = [], y0, q0
    while (y, q) <= (y1, q1):
        m = 3 * q; out.append(dt.date(y, m, [31, 30, 30, 31][q - 1])); q += 1
        if q == 5: y, q = y + 1, 1
    return out


def table():
    way1, way2 = clusters()
    rows = []
    for D in quarter_ends(2019, 1, 2025, 2):
        a, b, c = way1(D), way2(D), way1(D, lambda r: r['Certainty'] == 'Confirmed')
        r1, r2 = a[US] / a[CN], b[US] / b[CN]
        assert abs(r1 - r2) < 1e-9, (D, r1, r2)            # the two ways agree
        rows.append(('clusters', D.isoformat(), round(r1, 2), round(c[US] / c[CN], 2), round(100 * a[US] / sum(a.values())), round(100 * a[CN] / sum(a.values()))))
    n = json.loads(TALLY.read_text())
    for q, us in n['tot']['us'].items():
        y, qq = int(q[:4]), int(q[-1]); D = dt.date(y, 3 * qq, [31, 30, 30, 31][qq - 1])
        rows.append(('tally', D.isoformat(), round(us[0] / n['tot']['cn'][q][0], 2), '', '', ''))
    t = {(k, d): v for k, d, v, *_ in rows}
    for d, v in (('2023-12-31', 4.3), ('2024-12-31', 4.2), ('2025-12-31', 5.7), ('2026-06-30', 7.3)):
        assert round(t[('tally', d)], 1) == v, (d, t[('tally', d)])   # the values the verdict prints (s04)
    return rows


if __name__ == '__main__':
    rows = table()
    with open(HERE / 'gap_history.tsv', 'w', encoding='utf-8') as f:
        f.write('measure\tdate\tus_over_china\tconfirmed_only\tus_share_pct\tchina_share_pct\n')
        for r in rows: f.write('\t'.join(str(x) for x in r) + '\n')
    for r in rows: print(*r, sep='\t')
    n = found_by_year()
    for c in (CN, US): print('found, by first year operational:', c, ' '.join(f'{y}:{n.get((c, y), 0)}' for y in range(2017, 2026)))
