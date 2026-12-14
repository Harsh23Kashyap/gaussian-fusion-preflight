"""Independent density quadrature and identities; does not import study.py."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def integrate(row, w):
    a, b, va, vb = row['ma'], row['mb'], row['va'], row['vb']
    sd = math.sqrt(max(va,vb))
    lo, hi = min(a,b)-12*sd, max(a,b)+12*sd
    n = 8192
    h = (hi-lo)/n
    def f(x):
        la = -.5*math.log(2*math.pi*va)-(x-a)**2/(2*va)
        lb = -.5*math.log(2*math.pi*vb)-(x-b)**2/(2*vb)
        return math.exp(w*la+(1-w)*lb)
    val = h/3*(f(lo)+f(hi)+sum((4 if i%2 else 2)*f(lo+i*h) for i in range(1,n)))
    return -math.log(val)

def main():
    d=json.loads((ROOT/'analysis/results.json').read_text())
    assert len(d['cases'])==108
    max_error=0
    for r in d['cases']:
        for w, expected in [(r['integral_weight'],r['information']),(0,0),(1,0)]:
            got=integrate(r,w)
            max_error=max(max_error,abs(got-expected))
            assert abs(got-expected)<1e-7,(r['id'],w,got,expected)
        mid=integrate(r,.5)
        # Independent scalar Bhattacharyya distance identity.
        v=(r['va']+r['vb'])/2
        expected=(r['ma']-r['mb'])**2/(8*v)+.5*math.log(v/math.sqrt(r['va']*r['vb']))
        assert abs(mid-expected)<1e-7
        assert abs(integrate(r,r['printed_min_weight'])-r['printed_min_information'])<1e-7
    for b in range(1,37):
        g=[r for r in d['cases'] if r['base']==b]
        assert max(r['information'] for r in g)-min(r['information'] for r in g)<1e-10
        # Identical distributions can have numerical argmax ties; compare objectives.
        if not g[0]['identical']:
            assert max(r['integral_weight'] for r in g)-min(r['integral_weight'] for r in g)<1e-9
    for r in d['repeated_information']:
        assert abs(r['tempered_variance']*r['beta']-1)<1e-12
        assert r['normalized_variance']==1
    distinct=[r for r in d['cases'] if not r['identical']]
    assert d['summary']['information_lost']==sum(r['information']-r['printed_min_information']>1e-10 for r in distinct)
    report=dict(passed=True,cases=108,quadratures=540,max_error=max_error,checker='Independent original-density Simpson quadrature; midpoint identity; scale and repeat identities')
    (ROOT/'analysis/independent-check.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
