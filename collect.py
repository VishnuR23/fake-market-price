"""Resolved yes/no questions and their bets from Manifold (play-money market; API terms allow non-commercial research).
python collect.py list ; python collect.py bets      (one request at a time, about 2 a second; limit is 500 a minute)"""
import json,sys,time,urllib.request,urllib.parse
API="https://api.manifold.markets/v0/"
def get(p,**q):
    u=API+p+"?"+urllib.parse.urlencode(q)
    for t in range(6):
        try:
            time.sleep(.45); return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-script"}),timeout=30))
        except Exception as e:
            if t==5: raise
            time.sleep(3*2**t)
if sys.argv[1]=="list":
    S={}
    for topic in ("", "politics-default","economics-default","technology-default","ai","world-default","science-default","business","entertainment","us-politics","geopolitics","movies","space","climate","health","finance","elections"):
        for off in range(0,1000 if topic=="" else 600,100):
            q=dict(term="",filter="resolved",contractType="BINARY",sort="most-popular" if topic=="" else "resolve-date" if False else "newest",limit=100,offset=off)
            if topic: q["topicSlug"]=topic
            try: L=get("search-markets",**q)
            except Exception as e: print(topic,off,e); break
            for m in L: S.setdefault(m["id"],{**{k:m.get(k) for k in("id","question","url","createdTime","closeTime","resolutionTime","resolution","volume","uniqueBettorCount","token")},"topic":topic or "popular"})
            if len(L)<100 or L[-1]["createdTime"]<1788220800000 and topic: break   # before 1 Sep 2026
    json.dump(list(S.values()),open("data/raw_markets.json","w")); print(len(S))
if sys.argv[1]=="bets":
    import re
    D=86400000; SN=[1794243600000+7*D*k for k in range(7)]   # Mondays 9 Nov to 21 Dec 2026, 17:00 UTC
    BAD=re.compile(r"this market|manifold|mana\b|\bI\b|\bmy\b|\bme\b|nuclear|attack|kill|assassin|bomb|strike|war\b|weapon|death|die\b|dead|suicide|shoot|shot down|armed|military|evacuat|convince|comment|stock|bitcoin|btc|s&p|nasdaq|close above|close below|\bspy\b",re.I)
    K=[]
    for m in json.load(open("data/raw_markets.json")):
        if m["resolution"] not in("YES","NO") or BAD.search(m["question"]) or m["uniqueBettorCount"]<8: continue
        s=[t for t in SN if m["createdTime"]<t-6*D and m["resolutionTime"]>t+D]
        if s: K.append((m,s))
    out=[]
    for m,s in K:
        lo,hi=s[0]-7*D,s[-1]; B=[]; before=hi
        while True:
            L=get("bets",contractId=m["id"],limit=1000,beforeTime=before)
            B+=[(b["createdTime"],b["probBefore"],b["probAfter"],abs(b["amount"])) for b in L if not b.get("isRedemption")]
            if len(L)<1000 or L[-1]["createdTime"]<lo: break
            before=L[-1]["createdTime"]
        B.sort(); rows=[]
        for t in s:
            day=[]
            for d in range(7,-1,-1):
                e=t-d*D; prev=[b for b in B if b[0]<=e]; p=prev[-1][2] if prev else (B[0][1] if B else None)
                day.append((p,sum(b[3] for b in B if e-D<b[0]<=e)))
            rows.append(dict(snap=t,days=day))
        out.append({**m,"snaps":rows}); json.dump(out,open("data/with_bets.json","w"))
    print(len(out),"markets")
