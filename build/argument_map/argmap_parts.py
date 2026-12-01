"""Parts of the argument-map page beyond the chain (Nov 29, 2026): the series' built figures embedded as they stand, three
small charts drawn here, and the table of who else states a link. Every number drawn is tested on its fact's saved page or
saved words, or recomputed here from the saved data file; a failed test is appended to `problems` and stops the build."""
import csv, html, io, datetime, re
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUILT = HERE.parent / 'built'
PUB = HERE / 'public_inputs'      # inside the public repository: a copy of Epoch AI's file
EPOCH = PUB / 'epoch_benchmarked_models.csv' if PUB.is_dir() else HERE.parents[3] / 'research/primary/adj-data-epoch-benchmarked/body.bin'
INK, GREY, AXIS, GRID = '#191919', '#666666', '#c2c2c2', '#e7e7e7'


def figure(title, sub, body, note, typo, cls=''):
    return (f'<figure class="fig {cls}"><figcaption><h4>{typo(html.escape(title, quote=False))}</h4>'
            f'<p class="sub">{typo(html.escape(sub, quote=False))}</p></figcaption>{body}'
            + (f'<p class="fnote">{note}</p>' if note else '') + '</figure>')


def series_svg(stem):
    """The stage and phone drawings of a built figure of the series, unchanged but for their fixed size (the page sizes them).
    A stem ending _map is the map's own copy of a series figure, in this folder's built/ (the series site's built/ stays paused)."""
    out = []
    src = HERE / 'built' if stem.endswith('_map') else BUILT
    for suffix, cls in (('.html', 'wide'), ('.phone.html', 'narrow')):
        t = (src / (stem + suffix)).read_text(encoding='utf-8')
        svg = t[t.index('<svg'):t.rindex('</svg>') + 6]
        head = svg[:svg.index('>') + 1]
        new = re.sub(r'\s(width|height)="\d+"', '', head)
        assert 'viewBox' in new, stem
        svg = new + svg[len(head):]
        if cls == 'narrow':                       # the two copies stand in one page: their ids must differ
            for i in set(re.findall(r'\bid="([^"]+)"', svg)):
                svg = svg.replace(f'id="{i}"', f'id="{i}-p"').replace(f'#{i})', f'#{i}-p)').replace(f'"#{i}"', f'"#{i}-p"')
        out.append(f'<div class="svgw {cls}">{svg}</div>')
    return ''.join(out)


# ---------- link 2: five American labs ranked three ways
COMPUTE = [('OpenAI', 1743000, 'OpenAI 1,743,000'), ('Google DeepMind', 1583000, 'Google DeepMind 1,583,000'),
           ('Anthropic', 1190000, 'Anthropic 1,190,000'), ('Meta', 996000, 'Meta Superintelligence Labs 996,000'),
           ('xAI', 615000, 'SpaceXAI 615,000')]
ORGS = {'OpenAI': ['OpenAI'], 'Google DeepMind': ['Google DeepMind', 'Google'], 'Anthropic': ['Anthropic'], 'Meta': ['Meta AI'], 'xAI': ['xAI']}
RECOUNT = {'OpenAI': 21.52, 'Google DeepMind': 16.64, 'Anthropic': 21.53, 'Meta': 29.55, 'xAI': 10.91}   # the two earlier recounts


def lab_scores():
    rd = list(csv.DictReader(io.StringIO(EPOCH.read_text(encoding='utf-8', errors='replace'))))
    day = lambda s: datetime.date.fromisoformat(s[:10]) if re.match(r'\d{4}-\d{2}-\d{2}', s or '') else None
    now, then = datetime.date(2026, 11, 26), datetime.date(2025, 11, 26)
    out = {}
    for lab, names in ORGS.items():
        best = lambda cut: max(float(r['eci']) for r in rd if r['Organization'] in names and r.get('eci') and day(r['Version release date']) and day(r['Version release date']) <= cut)
        out[lab] = (best(now), round(best(now) - best(then), 2))
        assert out[lab][1] == RECOUNT[lab], (lab, out[lab])          # this build's computation equals the two recounts'
    return out


def epoch_row(org, display):
    """One model's score and range in Epoch AI's saved file (eci, low, high)."""
    for r in csv.DictReader(io.StringIO(EPOCH.read_text(encoding='utf-8', errors='replace'))):
        if r['Organization'] == org and r['Display name'] == display:
            return tuple(float(r[k]) for k in ('eci', 'eci_ci_low', 'eci_ci_high'))
    raise AssertionError(f'not in the saved file: {org} {display}')


def kimi_count():
    """American models released after June 9, 2026 that Epoch AI's file scores (one per model, its variants one score), and how many
    of them Kimi K3.1 Pro's 161.2 is at or above. The verdict prints 19 of 34 from two recounts."""
    rd = list(csv.DictReader(io.StringIO(EPOCH.read_text(encoding='utf-8', errors='replace'))))
    kimi = epoch_row('Moonshot', 'Kimi K3.1 Pro (xhigh)')[0]
    us = {}
    for r in rd:
        if r['Country (of organization)'] == 'United States of America' and r.get('eci') and r['Version release date'][:10] > '2026-06-09':
            us.setdefault(r['Model'], set()).add(float(r['eci']))
    assert all(len(v) == 1 for v in us.values()), 'a model with two scores'
    return sum(min(v) <= kimi for v in us.values()), len(us)


# ---------- the lag's direction by start date (Nov 29: whether it has widened since DeepSeek's R1 on the two longitudinal series).
# Straight-line fits, months of lag per year, on the verdict's own recounts.
LAGDIR = HERE.parent / 'data'
R1_DAY = datetime.date(2025, 1, 20)          # DeepSeek's R1, and the day of the lowest lag on Epoch AI's index
EPOCH_WAYS = ('first threshold', 'CI overlap', 'nearest score', 'linear crossing', 'tracker reference dates', 'China release clock')
ARENA_WAYS = ('lmarena_as_published', 'lmarena_release_dates', 'lmarena_same_board')


LEVEL = 0.1                                  # one standard for every record (version 14): a fitted slope within 0.1 months a year of zero is level


def _slope(pts):
    n = len(pts); mx = sum(x for x, _ in pts) / n; my = sum(y for _, y in pts) / n
    return sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts) * 365.25


def _epoch_ways():
    """{way: [(day, lag)]}: the daily lag on Epoch AI's index by each of the six ways, from recount 1."""
    rows = list(csv.DictReader(open(LAGDIR / 'fig06_lag/recount_1/lag_daily.tsv', encoding='utf-8'), delimiter='\t'))
    num = lambda v: bool(re.fullmatch(r'-?\d+(\.\d+)?', v or ''))
    ep = {w: [(datetime.date.fromisoformat(r['as_of']), float(r['lag_months'])) for r in rows if r['definition'] == w and num(r['lag_months'])]
          for w in EPOCH_WAYS}
    assert all(len(v) > 1000 for v in ep.values()), {w: len(v) for w, v in ep.items()}
    return ep


def _months(first, last):
    """The first day of every month from first to last, each (year, month)."""
    (y, m), out = first, []
    while (y, m) <= last:
        out.append(datetime.date(y, m, 1)); y, m = (y, m + 1) if m < 12 else (y + 1, 1)
    return out


def _fit(pts, start, end=None):
    """The straight-line slope, months a year, of (day, lag) points from start (to end)."""
    d0 = datetime.date(2023, 1, 1)
    return _slope([((d - d0).days, v) for d, v in pts if d >= start and (end is None or d <= end)])


def epoch_starts():
    """How far the direction on Epoch AI's index turns on the start: {start: (this page's rule, lowest and highest of the six ways)},
    months a year to the last day, from R1's day and from the first of each month from February 2025 to January 2026."""
    ep = _epoch_ways(); out = {}
    for s in [R1_DAY] + _months((2025, 2), (2026, 1)):
        v = {w: _fit(p, s) for w, p in ep.items()}
        out[s.isoformat()] = (v['first threshold'], min(v.values()), max(v.values()))
    return out


def epoch_signs():
    """Epoch AI's index: {start: (ways that widen, are level, narrow)}, of six, from R1's day and from the first of each month from
    October 2024 to January 2026."""
    ep = _epoch_ways(); out = {}
    for s in sorted([R1_DAY] + _months((2024, 10), (2026, 1))):
        v = [_fit(p, s) for p in ep.values()]
        out[s.isoformat()] = (sum(x > LEVEL for x in v), sum(abs(x) <= LEVEL for x in v), sum(x < -LEVEL for x in v))
    return out


def epoch_points():
    """Epoch AI's index: the gap between the two countries' best scores the day before R1, on R1's day and on Nov 26, 2026."""
    gap = {r['as_of']: float(r['eci_gap']) for r in csv.DictReader(open(LAGDIR / 'fig06_lag/recount_1/lag_daily.tsv', encoding='utf-8'), delimiter='\t')
           if r['definition'] == 'first threshold'}
    return gap['2025-01-19'], gap['2025-01-20'], gap['2026-11-26']


def epoch_same_dates():
    """Epoch AI's lag on the dates on which the chart draws the Progress Index (the first of each month from July 2024, and Nov 26,
    2026): how many, and their mean to 0.1 (recount a; recount b gives the same to 0.1)."""
    days = [d.isoformat() for d in _months((2024, 7), (2026, 11))] + ['2026-11-26']; out = set()
    rows = [r for r in _agreed() if r['series'] == 'epoch' and r['as_of'] in days]
    for col in ('lag_months_recount_a', 'lag_months_recount_b'):
        v = [float(r[col]) for r in rows]; out.add((len(v), round(sum(v) / len(v), 1)))
    assert len(out) == 1, out
    return out.pop()


def epoch_swing():
    """Epoch AI's index by this page's rule: the highest lag, the lowest after it, and the last."""
    p = _epoch_ways()['first threshold']; hi = max(p, key=lambda q: q[1])
    return hi[1], min(v for d, v in p if d >= hi[0]), p[-1][1]


def arena_starts():
    """The lowest slope on LMArena by any of the three ways from the first of any month from October 2024 to January 2026."""
    ag = list(csv.DictReader(open(LAGDIR / 'fig07_yardsticks/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    ser = {w: [(datetime.date.fromisoformat(r['as_of']), float(r['lag_months_recount_a'])) for r in ag if r['series'] == w] for w in ARENA_WAYS}
    return min(_fit(p, s) for p in ser.values() for s in _months((2024, 10), (2026, 1)))


def arena_2026_second():
    """LMArena, the second recount: the lowest and highest slope from January 2026 across the three ways (the first recount's
    are in lag_fits; the two differ on five readings of one way)."""
    ag = list(csv.DictReader(open(LAGDIR / 'fig07_yardsticks/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    v = [_fit([(datetime.date.fromisoformat(r['as_of']), float(r['lag_months_recount_b'])) for r in ag if r['series'] == w],
              datetime.date(2026, 1, 1)) for w in ARENA_WAYS]
    return min(v), max(v)


def over_year_months():
    """The months (year-month of each monthly reading) in which both recounts put the lag over 12 months: Epoch AI's index, LMArena by
    release dates, LMArena as published, LMArena on one leaderboard, and for the July 10, 2026 copy of Artificial Analysis's history with its
    estimated scores: first, last, how many, and the highest, to 0.1."""
    ag = _agreed(); both = lambda r: min(float(r['lag_months_recount_a']), float(r['lag_months_recount_b']))
    months = lambda s: [r['as_of'][:7] for r in ag if r['series'] == s and both(r) > 12]
    x = [(r['as_of'][:7], both(r)) for r in ag if r['series'] == 'aa_20260710_all' and both(r) > 12]
    return (months('epoch'), months('lmarena_release_dates'), months('lmarena_as_published'), months('lmarena_same_board'),
            (x[0][0], x[-1][0], len(x), round(max(v for _, v in x), 1)))


def aa_start_slopes():
    """Artificial Analysis's archived leaderboard: {start: slope} from the first of each month from October 2024 to December 2025 (the
    latest start that leaves six copies)."""
    ag = list(csv.DictReader(open(LAGDIR / 'aa_archive/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    pts = [(datetime.date.fromisoformat(r['day']), float(r['lag_second'])) for r in ag]
    starts = _months((2024, 10), (2025, 12))
    assert all(sum(d >= s for d, _ in pts) >= 6 for s in starts), 'a start leaves fewer than six copies'
    return {s.isoformat(): _fit(pts, s) for s in starts}


def archive_shifts():
    """The three places where one model's score moves sharply between one archived copy and the next (the model as the Chinese best or
    the match in both): DeepSeek R1, Qwen3 235B A22B 2507 (Reasoning) and GPT-5 (high), each (before, after) to 0.1."""
    ag = list(csv.DictReader(open(LAGDIR / 'aa_archive/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    def score(name, day):
        r = [r for r in ag if r['day'] == day][0]
        assert name in (r['china_model'], r['match_model']), (name, r)
        return float(r['china_score'] if r['china_model'] == name else r['match_score'])
    pairs = (('DeepSeek R1', '2025-02-10', '2025-03-14'), ('Qwen3 235B A22B 2507 (Reasoning)', '2025-08-14', '2025-09-15'),
             ('GPT-5 (high)', '2025-12-15', '2026-01-13'))
    return tuple((float(f'{score(n, a) + 1e-9:.1f}'), float(f'{score(n, b) + 1e-9:.1f}')) for n, a, b in pairs)


def aa_starts():
    """The highest slope on Artificial Analysis's archived leaderboard from the first of any month from March to December 2025."""
    ag = list(csv.DictReader(open(LAGDIR / 'aa_archive/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    pts = [(datetime.date.fromisoformat(r['day']), float(r['lag_second'])) for r in ag]
    starts = _months((2025, 3), (2025, 12))
    assert all(sum(d >= s for d, _ in pts) >= 6 for s in starts), 'a start leaves fewer than six copies'
    return max(_fit(pts, s) for s in starts)


PROGRESS_WAYS = ('first_threshold', 'floor', 'nearest_score', 'linear_crossing', 'china_release_clock')


def progress_fit():
    """Artificial Analysis's Progress Index (Dec 1): the daily lag from Dec 18, 2023 to Nov 26, 2026, read from the scores in its page
    as saved on Nov 26, 2026, by five ways, on which this page's two independent counts agree on every day
    (data/aa_progress/agreed_series.tsv); and the two counts' fits without o1-preview, with the gaps in points
    (data/aa_progress/sensitivity.tsv). Slopes are months a year, unrounded; first_threshold is this page's rule."""
    rows = list(csv.DictReader(open(LAGDIR / 'aa_progress/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    ser = {w: [] for w in PROGRESS_WAYS}; num = lambda v: float(v) if v else None
    for r in rows:
        a, b = num(r['lag_months_first']), num(r['lag_months_second'])
        assert (a is None) == (b is None) and (a is None or abs(a - b) <= 0.00011), r
        if b is not None: ser[r['way']].append((datetime.date.fromisoformat(r['day']), b))
    own = ser['first_threshold']
    assert len(rows) == 5375 and len(own) == 1075 and own[-1][0] == datetime.date(2026, 11, 26), (len(rows), len(own))
    rng = lambda start, end=None: (lambda v: (min(v), max(v)))([_fit(p, start, end) for p in ser.values()])
    sens = list(csv.DictReader(open(LAGDIR / 'aa_progress/sensitivity.tsv', encoding='utf-8'), delimiter='\t'))
    assert len(sens) == 12 and all(abs(float(r['first']) - float(r['second'])) <= 0.001 for r in sens), sens
    val = lambda test, way: [float(r['second']) for r in sens if r['test'] == test and r['way'] == way][0]
    full, without = 'all records, from 2025-01-20', 'without o1-preview, from 2025-01-20'
    assert all(abs(_fit(ser[w], R1_DAY) - val(full, w)) <= 0.0006 for w in PROGRESS_WAYS), 'the sensitivity table is not of this series'
    wo = [val(without, w) for w in PROGRESS_WAYS]
    ft = [r for r in rows if r['way'] == 'first_threshold']; us = {}
    for r in rows:
        if r['way'] in ('first_threshold', 'floor') and r['match_model']: us[r['match_model']] = (r['match_date'], float(r['match_score']))
    prev = max(v for k, v in us.items() if v[0] < us['o1-preview'][0])      # the American best before o1-preview, by date
    since = [v for d, v in own if d >= R1_DAY]; lone = [r['day'] for r in ft if r['china_model'] == ft[0]['china_model']]
    early = [p for p in ser.values() if p[0][0] <= datetime.date(2024, 1, 1)]
    return dict(r1=rng(R1_DAY), own=_fit(own, R1_DAY), y2026=rng(datetime.date(2026, 1, 1)),
                starts_max=max(_fit(p, s) for p in ser.values() for s in _months((2024, 10), (2026, 1))),
                without=(min(wo), max(wo)), own_without=val(without, 'first_threshold'), jump=us['o1-preview'][1] - prev[1],
                mean=sum(since) / len(since), last=own[-1][1], low=min(v for _, v in own), high=max(v for _, v in own),
                over_year_to=max(d for d, v in own if v > 12).isoformat(), lone=(ft[0]['china_model'], lone[-1]),
                from_2024=(min(_fit(p, datetime.date(2024, 1, 1)) for p in early), max(_fit(p, datetime.date(2024, 1, 1)) for p in early)),
                from_june=rng(datetime.date(2024, 6, 7)), today_model=ft[-1]['china_model'],
                today_released=datetime.date.fromisoformat(ft[-1]['china_date']).strftime('%b %-d'),
                n_2024=len(early), gap_r1=val('score gap in points, 2025-01-20', '-'), gap_now=val('score gap in points, 2026-11-26', '-'))


def points_gaps():
    """The Progress Index: the gap between the two countries' best scores the day before R1, on R1's day and on Nov 26, 2026. The two
    counts' gaps are in sensitivity.tsv; the day before's is the American best of R1's day less China's best that day, because neither
    count has an American model released on R1's day."""
    pg = progress_fit()
    rows = csv.DictReader(open(LAGDIR / 'aa_progress/agreed_series.tsv', encoding='utf-8'), delimiter='\t')
    cn = {r['day']: float(r['china_score']) for r in rows if r['way'] == 'first_threshold' and r['day'] in ('2025-01-19', '2025-01-20')}
    return pg['gap_r1'] + cn['2025-01-20'] - cn['2025-01-19'], pg['gap_r1'], pg['gap_now']


def progress_over_year():
    """{way: (the last day the Progress Index's lag is over 12 months, China's best model that day)}."""
    out = {}
    for r in csv.DictReader(open(LAGDIR / 'aa_progress/agreed_series.tsv', encoding='utf-8'), delimiter='\t'):
        if r['lag_months_second'] and float(r['lag_months_second']) > 12: out[r['way']] = max(out.get(r['way'], ('', '')), (r['day'], r['china_model']))
    return dict(sorted(out.items()))


def one_model():
    """One model left out at a time (Dec 1 UTC): on Epoch AI's index (its record models, five of the six ways: the sixth follows a tracker's
    own dates), LMArena (each model that led or was the match on a board; three ways, the second recount's dates), the Progress Index
    (its record models, five ways) and the archived leaderboard (each model that led or was the match in a copy). Every fit by two
    independent counts (data/record_tests/agreed_loo.tsv), which must agree. (lowest, highest) since R1's day, and where a left-out
    model turns a fit's sign from a month start."""
    rows = list(csv.DictReader(open(LAGDIR / 'record_tests/agreed_loo.tsv', encoding='utf-8'), delimiter='\t'))
    assert len(rows) == 10728 and all(abs(float(r['slope_first']) - float(r['slope_second'])) <= 0.002 for r in rows), 'the two counts differ'
    val = {(r['record'], r['left_out'], r['way'], r['start']): float(r['slope_second']) for r in rows}
    assert len({(r['record'], r['left_out'], r['country'], r['way'], r['start']) for r in rows}) == len(rows), 'a repeated row'
    r1 = R1_DAY.isoformat()
    span = lambda rec, way=None: (lambda v: (min(v), max(v)))(
        [x for (a, m, w, s), x in val.items() if a == rec and m != 'none' and s == r1 and way in (None, w)])
    turned = [(a, m, w, s, x) for (a, m, w, s), x in val.items() if m != 'none' and s != r1 and x * val[(a, 'none', w, s)] < 0]
    def turns(rec):
        out = {}
        for a, m, w, s, _ in turned:
            if a == rec: out.setdefault(m, {}).setdefault(w, []).append(s)
        return {m: {w: sorted(v) for w, v in ws.items()} for m, ws in out.items()}
    ep = [(s, x) for (a, m, w, s), x in val.items() if a == 'epoch' and m != 'none']
    return dict(epoch=span('epoch'), epoch_own=span('epoch', 'first threshold'), arena=span('lmarena'), progress=span('progress'),
                progress_own=span('progress', 'first_threshold'), archive=span('archive'),
                arena_turns=turns('lmarena'), progress_turns=turns('progress'),
                arena_low=min(x for a, *_, x in turned if a == 'lmarena'), progress_high=max(x for a, *_, x in turned if a == 'progress'),
                n_progress=sum(a == 'progress' and m == 'none' and s != r1 for a, m, w, s in val),
                epoch_turned_starts=sorted({s for a, m, w, s, _ in turned if a == 'epoch'}),
                epoch_low_by_start={s: min(x for q, x in ep if q == s) for s, _ in ep})


def progress_drawn():
    """The Progress Index's lag by this page's rule on the chart's days since July 2024 (the first of each month, and Nov 26, 2026):
    how many days, and their mean to 0.1."""
    rows = csv.DictReader(open(LAGDIR / 'aa_progress/agreed_series.tsv', encoding='utf-8'), delimiter='\t')
    lag = {r['day']: float(r['lag_months_second']) for r in rows if r['way'] == 'first_threshold'}
    days = [d.isoformat() for d in _months((2024, 7), (2026, 11))] + ['2026-11-26']
    return len(days), round(sum(lag[d] for d in days) / len(days), 1)


def lag_fits():
    """{(series, start): (low, high)} of fitted slopes across the ways of dating a match, rounded to 0.1 a year. Epoch AI's index: the
    daily lag of recount 1 by six ways (the verdict's six: from January 2024 they give its narrowing of 0.5 to 2.5, asserted by the
    build). LMArena: the monthly series both recounts agree on, by three ways."""
    d0 = datetime.date(2023, 1, 1); out = {}
    ep = _epoch_ways()
    ag = list(csv.DictReader(open(LAGDIR / 'fig07_yardsticks/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    ar = {w: [(datetime.date.fromisoformat(r['as_of']), float(r['lag_months_recount_a'])) for r in ag if r['series'] == w] for w in ARENA_WAYS}
    assert all(r['agree'] == 'yes' for r in ag if r['series'] in ('lmarena_as_published', 'lmarena_same_board', 'epoch'))
    for name, ser in (('epoch', ep), ('lmarena', ar)):
        for start in (datetime.date(2024, 1, 1), R1_DAY, datetime.date(2026, 1, 1)):
            s = [round(_slope([((d - d0).days, v) for d, v in pts if d >= start]), 1) for pts in ser.values()]
            out[(name, start.isoformat())] = (min(s), max(s))
    low = min(v for d, v in ep['first threshold'] if d >= datetime.date(2024, 1, 1))
    assert low == min(v for d, v in ep['first threshold'] if d.isoformat() == R1_DAY.isoformat()), 'the lowest lag is not on R1\'s day'
    return out


def own_rule_2026():
    """The slope, in months a year, of the lag on Epoch AI's index by this page's own rule (first threshold) from Jan 1, 2026."""
    d0 = datetime.date(2026, 1, 1)
    rows = csv.DictReader(open(LAGDIR / 'fig06_lag/recount_1/lag_daily.tsv', encoding='utf-8'), delimiter='\t')
    pts = [((datetime.date.fromisoformat(r['as_of']) - d0).days, float(r['lag_months'])) for r in rows
           if r['definition'] == 'first threshold' and r['lag_months'] and r['as_of'] >= '2026-01-01']
    assert len(pts) > 300, len(pts)
    return round(_slope(pts), 1)


def _agreed():
    return [r for r in csv.DictReader(open(LAGDIR / 'fig07_yardsticks/agreed_series.tsv', encoding='utf-8'), delimiter='\t')
            if r['lag_months_recount_a'] and r['lag_months_recount_b']]


def over_a_year():
    """The series (Epoch AI's and LMArena's three) whose lag passed 12 months at some point, by both recounts; stops when any
    recounted series, or any of the daily ways on Epoch AI's index, reaches 24 months."""
    ag = _agreed(); high = {}
    for r in ag:
        v = min(float(r['lag_months_recount_a']), float(r['lag_months_recount_b']))
        high[r['series']] = max(high.get(r['series'], -99), v)
        assert max(float(r['lag_months_recount_a']), float(r['lag_months_recount_b'])) < 24, r
    for r in csv.DictReader(open(LAGDIR / 'fig06_lag/recount_1/lag_daily.tsv', encoding='utf-8'), delimiter='\t'):
        assert not r['lag_months'] or float(r['lag_months']) < 24, r
    assert set(ARENA_WAYS) <= set(high) and 'epoch' in high, sorted(high)
    return sorted(s for s in ('epoch',) + ARENA_WAYS if high[s] > 12)


def arena_leaders():
    """The Chinese models level with or ahead of America's best on LMArena in any month since January 2024, by any of the three ways."""
    ag = [r for r in _agreed() if r['series'] in ARENA_WAYS and r['as_of'] >= '2024-01-01']
    assert len(ag) > 90, len(ag)
    return {r['china_model'] for r in ag if min(float(r['lag_months_recount_a']), float(r['lag_months_recount_b'])) <= 0}


def aa_months():
    """How many archived copies of Artificial Analysis's page the recounts use, and the months of the span that have none."""
    days = [r['day'] for r in csv.DictReader(open(LAGDIR / 'aa_archive/agreed_series.tsv', encoding='utf-8'), delimiter='\t')]
    span = [f'{y}-{m:02d}' for y in range(2024, 2027) for m in range(1, 13) if min(days)[:7] <= f'{y}-{m:02d}' <= max(days)[:7]]
    return len(days), [m for m in span if m not in {d[:7] for d in days}]


def aa_fit():
    """Artificial Analysis's own leaderboard (Nov 30): the lag inside each Internet Archive capture of its models page on which
    this page's two independent recounts agree (data/aa_archive/agreed_series.tsv: Oct 2024 to Jun 2026; captures cut short,
    captures carrying only the page's chart selection, and those with fewer than five Chinese models are left out by both).
    The straight-line slope from R1's day, in months a year, the range of slopes leaving out any one capture, the mean and
    count since then, and the lowest and highest lag of the whole agreed series."""
    ag = list(csv.DictReader(open(LAGDIR / 'aa_archive/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    assert len(ag) >= 15 and all(abs(float(r['lag_first']) - float(r['lag_second'])) <= 0.05 for r in ag), 'the two recounts differ'
    pts = [(datetime.date.fromisoformat(r['day']), float(r['lag_second'])) for r in ag]
    d0 = datetime.date(2023, 1, 1)
    since = [((d - d0).days, v) for d, v in pts if d >= R1_DAY]
    loo = [_slope(since[:i] + since[i + 1:]) for i in range(len(since))]
    lo, hi = min(pts, key=lambda p: p[1]), max(pts, key=lambda p: p[1])
    return dict(slope=round(_slope(since), 2), slope_first=round(_slope([((d - d0).days, v) for d, v in pts]), 2), loo=(round(min(loo), 1), round(max(loo), 1)), mean=round(sum(v for _, v in since) / len(since), 1),
                n=len(since), first=pts[0][0], last=pts[-1][0], low=lo, high=hi)


def arena_2024():
    """LMArena's fitted slopes from January 2024, months a year, one per way (the monthly values of recount a, on which the
    agreed series rests); premise 1 prints that two widen and one narrows."""
    d0 = datetime.date(2023, 1, 1)
    ag = list(csv.DictReader(open(LAGDIR / 'fig07_yardsticks/agreed_series.tsv', encoding='utf-8'), delimiter='\t'))
    return {w: round(_slope([((datetime.date.fromisoformat(r['as_of']) - d0).days, float(r['lag_months_recount_a'])) for r in ag
                             if r['series'] == w and r['as_of'] >= '2024-01-01']), 1) for w in ARENA_WAYS}


def score_gap():
    """Epoch AI's file: the best American and the best Chinese score (premise 1's card and the yardsticks note print the gap)."""
    rd = [r for r in csv.DictReader(io.StringIO(EPOCH.read_text(encoding='utf-8', errors='replace'))) if r.get('eci')]
    best = lambda c: max(float(r['eci']) for r in rd if r['Country (of organization)'] == c)
    return best('United States of America'), best('China')


def china_ahead():
    """Months of 2025 in which China is level or ahead (a lag of zero or less) in each of the two later copies of Artificial
    Analysis's history, recounted without its estimated scores (data/fig07_yardsticks/level_months.tsv, both recounts)."""
    rows = list(csv.DictReader(open(LAGDIR / 'fig07_yardsticks/level_months.tsv', encoding='utf-8'), delimiter='\t'))
    out = {}
    for r in rows:
        assert r['lag_recount_a'] == r['lag_recount_b'], r
        if r['as_of'][:4] == '2025' and float(r['lag_recount_a']) <= 0: out[r['copy']] = out.get(r['copy'], 0) + 1
    return out


def tally_gap():
    """{date: America's AI computing as a multiple of China's}, the tally rows of gap_history.tsv."""
    rows = csv.DictReader(open(HERE / 'gap_history.tsv', encoding='utf-8'), delimiter='\t')
    return {r['date']: float(r['us_over_china']) for r in rows if r['measure'] == 'tally'}


def labs_slope(refs, problems, sq):
    scores = lab_scores(); h01 = refs.rows['h01']
    for lab, n, needle in COMPUTE:
        if sq(needle) not in sq(h01['exact_words']): problems.append((['h01'], 'chart number: ' + needle))
    refs.number('h01'); refs.number('h43')
    c = {l: n / 1e6 for l, n, _ in COMPUTE}
    cols = [sorted(c, key=lambda l: -c[l]), sorted(scores, key=lambda l: -scores[l][0]), sorted(scores, key=lambda l: -scores[l][1])]
    n_of = {l: n for l, n, _ in COMPUTE}      # rounded half up from the whole number, as the verdict prints it (0.615 is 0.62)
    val = [lambda l: str((Decimal(n_of[l]) / 1000000).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)), lambda l: f'{scores[l][0]:.1f}', lambda l: f'{scores[l][1]:.1f}']

    def draw(w, h, xs, y0, dy, phone):
        e = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Five American labs ranked by computing, by best model and by twelve-month gain." font-family="WRInter, serif">']
        y = lambda r: y0 + r * dy
        heads = (('Computing, end 2025', 'Best model', 'Gain, 12 months') if phone else
                 ('Computing, end of 2025', 'Best model, Nov 26, 2026', 'Gain in twelve months'))
        anchors = ('end', 'middle', 'start'); hx = (xs[0] + 12, xs[1], xs[2] - 12)
        for i, t in enumerate(heads):
            e.append(f'<text x="{hx[i]}" y="{16 if phone else 20}" font-size="{12.5 if phone else 14}" font-weight="700" fill="{INK}" text-anchor="{anchors[i]}">{t}</text>')
        if not phone:
            for i, t in enumerate(('million H100-equivalents', "Epoch AI's index", 'index points')):
                e.append(f'<text x="{hx[i]}" y="38" font-size="12.5" fill="{GREY}" text-anchor="{anchors[i]}">{t.replace(chr(39), "’")}</text>')
        for lab in c:                                                   # the lines first, the dots over them
            pts = ' '.join(f'{xs[i]},{y(cols[i].index(lab))}' for i in range(3))
            e.append(f'<polyline points="{pts}" fill="none" stroke="#999999" stroke-width="2"><title>{lab}</title></polyline>')
        for i in range(3):
            for r, lab in enumerate(cols[i]):
                e.append(f'<circle cx="{xs[i]}" cy="{y(r)}" r="5" fill="{INK}" stroke="#ffffff" stroke-width="2"/>')
                v = val[i](lab)
                if i == 1:                      # a white box under the score: a steep line passes between the digits of an outline alone
                    bw = 8.2 * sum(ch.isdigit() for ch in v) + 4 * v.count('.') + 6
                    e.append(f'<rect x="{xs[1] - bw / 2:.1f}" y="{y(r) - 23}" width="{bw:.1f}" height="15" fill="#ffffff"/>')
                    e.append(f'<text x="{xs[1]}" y="{y(r) - 11}" font-size="{12.5 if phone else 13}" fill="{INK}" font-weight="700" text-anchor="middle" '
                             f'stroke="#ffffff" stroke-width="4" paint-order="stroke" style="font-variant-numeric:tabular-nums">{v}</text>')
                elif phone:
                    x, a = (xs[0] - 12, 'end') if i == 0 else (xs[2] + 12, 'start')
                    e.append(f'<text x="{x}" y="{y(r) - 2}" font-size="13" fill="{INK}" text-anchor="{a}">{lab}</text>')
                    e.append(f'<text x="{x}" y="{y(r) + 13}" font-size="12.5" font-weight="700" fill="{INK}" text-anchor="{a}" style="font-variant-numeric:tabular-nums">{v}</text>')
                else:
                    x, a = (xs[0] - 14, 'end') if i == 0 else (xs[2] + 14, 'start')
                    parts = (f'{lab}  <tspan font-weight="700">{v}</tspan>' if i == 0 else f'<tspan font-weight="700">{v}</tspan>  {lab}')
                    e.append(f'<text x="{x}" y="{y(r) + 5}" font-size="15" fill="{INK}" text-anchor="{a}" xml:space="preserve" style="font-variant-numeric:tabular-nums">{parts}</text>')
        return ''.join(e) + '</svg>'

    return (f'<div class="svgw wide slope">{draw(880, 310, (300, 440, 580), 76, 52, False)}</div>'
            f'<div class="svgw narrow">{draw(358, 330, (124, 179, 234), 58, 58, True)}</div>')


# ---------- link 2: the compute gap further back (the tally's early points shaded as not like for like)
BLUE = '#257de0'                                    # the tally's colour in the series panel (built/06_lag)
BAND = (datetime.date(2022, 1, 1), datetime.date(2024, 11, 15))   # the tally's points from 2022 Q1 to 2024 Q3
MONTH = {3: 'March', 6: 'June', 9: 'September', 12: 'December'}


def gap_history(note, title, problems):
    """Both measures recomputed from the saved files (compute_gap_history.table, which asserts its two ways agree and the tally's
    values the verdict prints); the saved table must equal it; the note's and title's numbers are tested against it."""
    import compute_gap_history as G
    rows = G.table()
    saved = [l.split('\t') for l in (HERE / 'gap_history.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    assert [[str(x) for x in r] for r in rows] == saved, 'gap_history.tsv is not this build\'s computation: rerun compute_gap_history.py'
    d = datetime.date.fromisoformat
    cl = [(d(r[1]), r[2], r[3]) for r in rows if r[0] == 'clusters']
    ta = [(d(r[1]), r[2]) for r in rows if r[0] == 'tally']
    at = lambda s, D: next(x for x in s if x[0] == D)
    ends = [at(cl, datetime.date(y, 12, 31))[2] for y in (2019, 2020, 2021)]
    n = G.found_by_year(); cn = lambda ys: sum(n.get((G.CN, y), 0) for y in ys); us = lambda ys: sum(n.get((G.US, y), 0) for y in ys)
    e24 = datetime.date(2024, 12, 31)
    claims = [f'{min(ends):.2f} to {max(ends):.2f} at the ends of 2019 to 2021',
              f'{at(cl, datetime.date(2023, 12, 31))[2]:.1f} at the end of 2023', f'{at(cl, datetime.date(2025, 6, 30))[2]:.1f} in mid 2025',
              f'{cn((2018, 2019, 2020))} Chinese clusters that came online from 2018 to 2020 and {cn((2021, 2022))} in 2021 and 2022',
              f'against {us((2018, 2019, 2020))} and {us((2021, 2022))} American ones']
    for c in claims:
        if c not in note: problems.append((['am13'], 'figure number not as computed: ' + c))
    e = (at(cl, e24)[1], at(cl, e24)[2], at(ta, e24)[1])
    if not ('about four to five times' in title and all(3.95 <= v < 5 for v in e)): problems.append((['am13'], f'title numbers: {e}'))
    close = [v for D, a, b in cl if datetime.date(2019, 12, 31) <= D <= datetime.date(2022, 3, 31) for v in (a, b)]
    if not ('ran close from late 2019 to early 2022' in title and len(close) == 20 and all(0.6 <= v <= 1.35 for v in close)):
        problems.append((['am13'], 'title: ran close from late 2019 to early 2022'))
    return cl, ta


def gap_chart(cl, ta):
    x0d, x1d = datetime.date(2019, 1, 1), datetime.date(2027, 1, 1)
    frac = lambda D: (D - x0d).days / (x1d - x0d).days
    like = datetime.date(2024, 12, 31)

    def draw(w, h, L, R, T, B, phone):
        X = lambda D: L + frac(D) * (R - L)
        Y = lambda v: B - v / 9 * (B - T)
        fs, small = (12.5, 12) if phone else (13.5, 12.5)
        e = [f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="America\'s AI computing as a multiple of China\'s, 2019 to 2026, on '
             f'known GPU clusters and on this project\'s chip tally; the tally\'s points before the end of 2024 are shaded as not like '
             f'for like." font-family="WRInter, serif">']
        bx0, bx1 = X(BAND[0]), X(BAND[1])
        e.append(f'<rect x="{bx0:.1f}" y="{T - 6}" width="{bx1 - bx0:.1f}" height="{B - T + 6}" fill="#ececec"><title>2022 to the third '
                 f'quarter of 2024: the tally is not like for like</title></rect>')
        lab = (["Shaded: this project's tally is not like for like", 'It counts chips arriving from January 2022, not earlier stock,',
                'and holds Chinese-made chips only from 2024'] if not phone else
               ["Shaded: the tally is not like for like", 'It counts chips arriving from Jan 2022 only,', 'and Chinese-made chips only from 2024'])
        lx = 12 if phone else bx0
        for i, t in enumerate(lab):
            e.append(f'<text x="{lx:.1f}" y="{16 + i * (16 if phone else 17)}" font-size="{small if i else fs}" fill="{INK if i == 0 else GREY}"'
                     f'{" font-weight=\"700\"" if i == 0 else ""}>{t.replace(chr(39), "’")}</text>')
        if not phone:
            e.append(f'<line x1="{bx0:.1f}" y1="{T - 6}" x2="{bx0:.1f}" y2="56" stroke="#999999" stroke-width="1"/>')
        for v in (0, 2, 4, 6, 8):
            e.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{R}" y2="{Y(v):.1f}" stroke="{AXIS if v == 0 else GRID}" stroke-width="1"/>')
            e.append(f'<text x="{L - 8}" y="{Y(v) + 4:.1f}" font-size="{small}" fill="{GREY}" text-anchor="end" '
                     f'style="font-variant-numeric:tabular-nums">{v}</text>')
        e.append(f'<text x="{L - 8}" y="{T - 12}" font-size="{small}" fill="{GREY}" text-anchor="end">times</text>' if not phone else '')
        e.append(f'<line x1="{L}" y1="{Y(1):.1f}" x2="{R}" y2="{Y(1):.1f}" stroke="#999999" stroke-width="1.5"/>')
        e.append(f'<text x="{R}" y="{Y(1) - 6:.1f}" font-size="{small}" fill="{GREY}" text-anchor="end">Even</text>')
        for y in range(2019, 2027):
            e.append(f'<line x1="{X(datetime.date(y, 1, 1)):.1f}" y1="{B}" x2="{X(datetime.date(y, 1, 1)):.1f}" y2="{B + 5}" stroke="{AXIS}"/>')
            e.append(f'<text x="{X(datetime.date(y, 7, 2)):.1f}" y="{B + 20}" font-size="{small}" fill="{GREY}" text-anchor="middle">'
                     f'{y if not phone or y in (2019, 2022, 2026) else "’" + str(y)[2:]}</text>')
        pts = lambda s: ' '.join(f'{X(D):.1f},{Y(v):.1f}' for D, v, *_ in s)
        e.append(f'<polyline points="{pts(cl)}" fill="none" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>')
        early = [p for p in ta if p[0] <= like]; late = [p for p in ta if p[0] >= like]
        e.append(f'<polyline points="{pts(early)}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-dasharray="5 4" stroke-linejoin="round"/>')
        e.append(f'<polyline points="{pts(late)}" fill="none" stroke="{BLUE}" stroke-width="2" stroke-linejoin="round"/>')
        when = lambda D: f'{MONTH[D.month]} {D.year}'
        for D, v, c in cl:
            e.append(f'<circle cx="{X(D):.1f}" cy="{Y(v):.1f}" r="8" fill="#ffffff" fill-opacity="0"><title>{when(D)}: {v:.1f} times on known '
                     f'clusters (confirmed clusters only: {c:.1f})</title></circle>')
        for D, v in ta:
            e.append(f'<circle cx="{X(D):.1f}" cy="{Y(v):.1f}" r="8" fill="#ffffff" fill-opacity="0"><title>{when(D)}: {v:.1f} times on the '
                     f'chip tally{"; not like for like" if D < like else ""}</title></circle>')
        val = lambda D, v, dy, colour=INK, dx=0, anchor='middle': (
            f'<circle cx="{X(D):.1f}" cy="{Y(v):.1f}" r="4" fill="{colour}" stroke="#ffffff" stroke-width="2"/>'
            f'<text x="{X(D) + dx:.1f}" y="{Y(v) + dy:.1f}" font-size="{fs}" font-weight="700" fill="{INK}" text-anchor="{anchor}" stroke="#ffffff" '
            f'stroke-width="4" paint-order="stroke" style="font-variant-numeric:tabular-nums">{v:.1f}</text>')
        g = lambda s, D: next(x for x in s if x[0] == D)
        e.append(val(datetime.date(2021, 12, 31), g(cl, datetime.date(2021, 12, 31))[1], 20))
        e.append(val(datetime.date(2023, 12, 31), g(cl, datetime.date(2023, 12, 31))[1], 4, dx=8, anchor='start'))
        e.append(val(like, g(cl, like)[1], -11))
        e.append(val(like, g(ta, like)[1], 17, BLUE, dx=7, anchor='start'))
        last = ta[-1]
        e.append(val(last[0], last[1], -11, BLUE) if phone else
                 f'<circle cx="{X(last[0]):.1f}" cy="{Y(last[1]):.1f}" r="4" fill="{BLUE}" stroke="#ffffff" stroke-width="2"/>')
        if phone:
            e.append(f'<text x="{X(last[0]) - 10:.1f}" y="{Y(last[1]) - 30:.1f}" font-size="{small}" fill="{INK}" text-anchor="end">Chip tally</text>')
            e.append(f'<text x="{L + 4}" y="{Y(3.5):.1f}" font-size="{small}" fill="{INK}">GPU clusters</text>'
                     f'<text x="{L + 4}" y="{Y(3.5) + 15:.1f}" font-size="{small}" fill="{INK}">found by Epoch AI</text>')
        else:
            e.append(f'<text x="{X(last[0]) + 12:.1f}" y="{Y(last[1]) + 5:.1f}" font-size="{fs}" fill="{INK}" xml:space="preserve" '
                     f'style="font-variant-numeric:tabular-nums"><tspan font-weight="700">{last[1]:.1f}</tspan>  {when(last[0])}</text>')
            e.append(f'<text x="{X(last[0]) + 12:.1f}" y="{Y(last[1]) + 23:.1f}" font-size="{small}" fill="{INK}">This project’s chip tally</text>')
            e.append(f'<text x="{L + 8}" y="{Y(2.75):.1f}" font-size="{fs}" fill="{INK}">GPU clusters found by Epoch AI</text>')
        return ''.join(e) + '</svg>'

    return (f'<div class="svgw wide">{draw(880, 384, 44, 720, 92, 344, False)}</div>'
            f'<div class="svgw narrow">{draw(358, 366, 30, 344, 84, 328, True)}</div>')


# ---------- small charts on the page's own tracks (HTML rows; they reflow for a phone)
def track_chart(rows, ticks, lo, hi, refs):
    """rows: (label html, [(value, kind)], range or None, [(value, text, side)]); kind 'dot' or 'open'."""
    pos = lambda v: (v - lo) / (hi - lo) * 100
    guides = ''.join(f'<i{" class=\"one\"" if strong else ""} style="left:{pos(v):.2f}%"></i>' for v, _, strong in ticks)
    out = ['<div class="frow axis"><div class="flab"></div><div class="ftrack">'
           + ''.join(f'<span style="left:{pos(v):.2f}%">{t}</span>' for v, t, _ in ticks) + '</div></div>']
    for label, marks, rng, texts in rows:
        m = guides
        if rng: m += f'<span class="rng" style="left:{pos(rng[0]):.2f}%;width:{pos(rng[1]) - pos(rng[0]):.2f}%"></span>'
        for v, kind in marks: m += f'<span class="dot{" open" if kind == "open" else ""}" style="left:{pos(v):.2f}%"></span>'
        for v, t, side in texts:
            m += (f'<span class="val" style="right:calc({100 - pos(v):.2f}% + 10px)">{t}</span>' if side == 'left'
                  else f'<span class="val" style="left:calc({pos(v):.2f}% + 10px)">{t}</span>')
        out.append(f'<div class="frow"><div class="flab">{label}</div><div class="ftrack">{m}</div></div>')
    return f'<div class="forest">{"".join(out)}</div>'


SHARE = [  # label, before, after, printed before, printed after, fact, words that must stand in the fact's saved words
    ("Anthropic: the share of its AI research that Claude leads, February to August 2026", 1, 26, 'under 1%', '26%', 'ta49',
     ['from under 1% in February to 26% in August']),
    ("OpenAI: its agents' success without human help on tasks of two to four hours, March to October 2026", 23, 46, '23%', '46%', 'g22',
     ['rose from 23% to 46%']),
    ("OpenAI: the same on tasks of four to eight hours", 13, 35, '13%', '35%', 'g22', ['rose from 13% to 35%']),
    ("Google DeepMind: pull requests fully delegated to AI, April to September 2026", 7.5, 11.9, '7.5%', '11.9%', 'am01',
     ['increased from 7.5% in April to 11.9% in September 2026']),
]


def share_chart(refs, problems, sq, typo):
    rows = []
    for label, a, b, pa, pb, fid, needles in SHARE:
        for nd in needles:
            if sq(nd) not in sq(refs.rows[fid]['exact_words']): problems.append(([fid], 'chart number: ' + nd))
        n = refs.number(fid)
        rows.append((f'{typo(html.escape(label, quote=False))}<sup><a href="#r{n}">{n}</a></sup>', [(a, 'open'), (b, 'dot')], (a, b),
                     [(a, pa, 'left'), (b, pb, 'right')]))
    return track_chart(rows, [(0, '0', True), (25, '25%', False), (50, '50%', False)], -14, 62, refs)


RAND = [(3, 20.4, 45.8, '3 Fast 20.4 33.8 45.8 57.5'), (6, 20.2, 52.8, '6 Fast 20.2 27.0 52.8 66.2'),
        (12, 20.6, 56.6, '12 Fast 20.6 22.8 56.6 71.3'), (24, 21.6, 62.0, '24 Fast 21.6 16.4 62.0 79.1')]


def rand_chart(refs, problems, sq):
    n = refs.number('j23'); rows = []
    for months, conv, dom, needle in RAND:
        if sq(needle) not in sq(refs.rows['j23']['exact_words']): problems.append((['j23'], 'chart number: ' + needle))
        rows.append((f'A head start of {months} months<sup><a href="#r{n}">{n}</a></sup>', [(conv, 'open'), (dom, 'dot')], None,
                     [(conv, f'{conv:.0f}%', 'left'), (dom, f'{dom:.0f}%', 'right')]))
    return track_chart(rows, [(0, '0', True), (25, '25%', False), (50, '50%', False), (75, '75%', False)], -8, 84, refs)


# ---------- who else states a link
WHO = [  # who, when, link(s), how, words with their reference
    # Nov 30, a reader's finding: the first quotation sits inside the hedge that names its model's limitation; shown whole
    ("Institute for Progress", "October 2026", "1 and 4", "Asserts; its own model leaves the speed-up out",
     'A lasting efficiency edge "might be likely given US AI companies are increasingly using their compute advantage to automate AI R&D", '
     'which its model leaves out, "a key limitation" {{e58}}; of the lead its policies would add: "These gains will compound, and even a '
     'few months of added lead could be highly meaningful by the end of 2027" {{am11}}.'),
    ("Google DeepMind, in its own report", "October 2026", "1", "Says the opposite, for its own lab",
     'There is "currently no significant end-to-end acceleration of AI R&D, AI-driven or otherwise", though "some components of AI R&D are being automated" {{g30}}.'),
    ("Onni Aarne, in The Substrate", "February 2026", "4", "Asserts as possible",
     'Feedback loops that favour incumbents "may create first-mover advantages strong enough to make an early lead from chip controls nearly unassailable" {{h56}}.'),
    ("Oren Cass, to a House committee", "January 2026", "Another route", "Asserts",
     '"constraining China\'s compute access has compounding benefits over time: as each generation of AI model demands more compute, it will fall further and further behind" {{e19}}.'),
    ("Jake Sullivan and Tal Feldman", "January 2026", "1 and 3", "Ask, and make the policy depend on the answers",
     '"Will AI progress accelerate toward superintelligence, or plateau for an extended period? Will breakthroughs be easy to copy, or will catching up become difficult and costly? And is China truly racing for the frontier, or is it putting its resources elsewhere on the assumption that it can imitate and commodify later?" {{j27}} '
     'Where it accelerates, catching up is hard and China races at full speed, "Washington would tighten export controls to the limits of enforceability" {{j28}}.'),
    ("Jake Sullivan", "February 2026", "3 and 4", "States the other case",
     'If any advance by one company "can be rapidly followed by another company", "we\'re in much less of a winner-take-all world"; he calls it "a totally credible scenario" {{e63}}.'),
    ("Nathan Lambert, who writes on open models", "September 2026", "3", "Says the copying adds little",
     'If copying of American models were fully prevented, the gap to China\'s open models "would only increase by 1-2 months" {{ua03}}.'),
    ("Ben Buchanan, an AI adviser to President Biden", "January and November 2026", "4", "A lead to spend, not to keep",
     'China\'s dependence on American computing was a way "to build a lead for the United States. And then to, if you\'d like, spend that lead on safety" {{zc34}}. '
     'He helped write some of the chip controls and says: "I do some advising for Anthropic and other cyber and AI companies" {{e66}}.'),
    ("A congressional commission", "November 2026", "4", "Says time, not permanence",
     'The controls\' "value is primarily in buying time rather than permanently preventing Chinese technological progress" {{j29}}.'),
    ("RAND", "February 2026", "4", "Says months change how far a lead grows more than whether it lasts",
     'In its simulations the length of a head start "mainly affects severity, not regime incidence": how far a lead grows, not how often it lasts {{j24}}.'),
    ("China's cybersecurity standards committee (TC260), guided by the internet regulator", "September 2026", "1", "States the same premise",
     'AI "has demonstrated a self-accelerating trend of model and algorithm autonomous learning, optimization, and recursive self-improvement" {{i57}}.'),
    ("Three writers in China's Economic Observer", "Undated", "2", "State it from the other side",
     "American labs quickly absorb Chinese teams' efficiency gains, add ten times the computing, and the gap opens again (in this page's English) {{f84}}."),
]


def who_table(R, typo):
    rows = []
    for who, when, links, how, words in WHO:
        rows.append(f'<div class="wrow"><div class="wwho"><b>{typo(html.escape(who, quote=False))}</b>'
                    + (f'<span>{html.escape(when)}</span>' if when else '') + '</div>'
                    f'<div class="wlink"><span class="cap">Link</span> {html.escape(links)}</div>'
                    f'<div class="wwords">{R(words)}</div><div class="whow">{typo(html.escape(how, quote=False))}</div></div>')
    return ('<div class="who"><div class="wrow whead"><div class="cap">Who and when</div><div class="cap">Link</div>'
            '<div class="cap">In their words</div><div class="cap">How they put it</div></div>' + ''.join(rows) + '</div>')
