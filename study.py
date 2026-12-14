"""Finite scalar source-formula diagnostic; no author code is executed."""
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def information(w, ma, mb, va, vb):
    q = w / va + (1 - w) / vb
    b = w * ma / va + (1 - w) * mb / vb
    c = w * ma * ma / va + (1 - w) * mb * mb / vb
    return .5 * (w * math.log(va) + (1 - w) * math.log(vb) + math.log(q) + c - b * b / q)

def printed(w, ma, mb, va, vb):
    v = w * va + (1 - w) * vb
    return .5 * (math.log(v) - w * math.log(va) - (1 - w) * math.log(vb)) + .5 * w * (1 - w) * (ma - mb) ** 2 * v

def main():
    weights = [i / 1000 for i in range(1001)]
    rows = []
    base = 0
    for va in [.25, 1., 4.]:
        for vb in [.25, 1., 4.]:
            for delta in [0., .5, 2., 5.]:
                base += 1
                for scale in [.1, 1., 10.]:
                    a, b = va * scale ** 2, vb * scale ** 2
                    m = delta * scale
                    ic = [information(w, 0, m, a, b) for w in weights]
                    pc = [printed(w, 0, m, a, b) for w in weights]
                    best = max(range(1001), key=ic.__getitem__)
                    low = min(range(1001), key=pc.__getitem__)
                    high = max(range(1001), key=pc.__getitem__)
                    rows.append(dict(id=f'G{base:02d}-{scale:g}', base=base, scale=scale, ma=0, mb=m, va=a, vb=b,
                        identical=va == vb and delta == 0, integral_weight=weights[best], printed_min_weight=weights[low],
                        printed_max_weight=weights[high], information=ic[best], printed_min_information=ic[low],
                        grid=[dict(w=weights[i], integral=ic[i], printed=pc[i]) for i in range(0, 1001, 10)]))
    distinct = [r for r in rows if not r['identical']]
    unit_changes = []
    for i in range(1, 37):
        group = [r for r in rows if r['base'] == i]
        v = [r['printed_max_weight'] for r in group]
        unit_changes.append(dict(base=i, spread=max(v)-min(v)))
    repeat = [dict(prior_ratio=r, beta=.5*math.log(r), tempered_variance=1/(.5*math.log(r)), normalized_variance=1.) for r in [1.25,2,4,16,64]]
    summary = dict(cases=len(rows), distinct=len(distinct), information_lost=sum(r['information']-r['printed_min_information']>1e-10 for r in distinct),
        unit_sensitive_pairs=sum(r['spread']>1e-6 for r in unit_changes), max_weight_spread=max(r['spread'] for r in unit_changes),
        identical_controls=sum(r['identical'] for r in rows), interpretation='Printed-formula diagnostic, not author implementation or full RESIN reproduction.')
    result = dict(summary=summary, cases=rows, unit_changes=unit_changes, repeated_information=repeat)
    (ROOT/'analysis/results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(summary, indent=2))

if __name__ == '__main__':
    main()
