import math, re, statistics
from collections import Counter

def words(s):
    return re.findall(r"[a-z0-9]+", s.lower())

def analyze(x):
    rows = []
    def emit(label, score, evidence):
        if not math.isfinite(score) or not 0 <= score <= 100:
            raise ValueError("Invalid score")
        rows.append(dict(label=str(label), score=round(score, 2), evidence=evidence))

    y=x["orders"]
    if len(y)<5 or min(y)<0 or not sum(y[3:]):
        raise ValueError("Need five periods and positive validation demand")
    def trend(a):
        slope,offset=statistics.linear_regression(range(len(a)),a)
        return max(0,slope*len(a)+offset)
    for k,f in [("Recent average",lambda a:statistics.mean(a[-3:])),("Last period",lambda a:a[-1]),("Linear trend",trend)]:
        err=sum(abs(y[i]-f(y[:i])) for i in range(3,len(y)))/sum(y[3:])
        emit(k,max(0,100*(1-err)),f"Next forecast {f(y):.1f} units · WAPE {err:.1%}")

    if not rows:
        raise ValueError("Supply at least one record")
    return sorted(rows, key=lambda r: -r["score"])
