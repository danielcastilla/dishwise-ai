"""Rank normalized dish observations from JSON on stdin. No network dependencies."""
import json, sys
from collections import defaultdict, Counter

def rank(rows):
    groups = defaultdict(dict)
    for r in rows:
        dish, rid, sentiment = r['dish'].strip(), str(r['review_id']), r['sentiment']
        if not dish or not rid or sentiment not in ('positive','negative','mixed','neutral'):
            raise ValueError('Invalid observation')
        key = dish.casefold()
        old = groups[key].get(rid)
        if old is None or old == 'neutral': groups[key][rid] = sentiment
        elif sentiment != 'neutral' and old != sentiment: groups[key][rid] = 'mixed'
    out = []
    for dish, reviews in groups.items():
        c = Counter(reviews.values()); n = c['positive']+c['negative']+c['mixed']
        if not n: continue
        out.append(dict(dish=dish, positive=c['positive'], negative=c['negative'], mixed=c['mixed'], neutral=c['neutral'], observations=n, score=round((c['positive']+.5*c['mixed']+2)/(n+4),6), sample_confidence='low' if n<5 else 'medium' if n<15 else 'high'))
    return sorted(out,key=lambda r:(-r['score'],-r['observations'],r['dish']))
if __name__ == '__main__':
    print(json.dumps(rank(json.load(sys.stdin)),ensure_ascii=False,indent=2))
