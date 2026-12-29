"""Pick 40 questions, one per event as far as possible, from data/with_bets.json. Chosen by reading the question text and price only."""
import json,time
IDS="tyNgzgQQQc Aq22ZAEPsR dLEZL5CLgc dP822ZztL8 lUSlZCgE2g shSA2PtA6z IPlQIAOZ2C 2UPO2Rd5Ig 8N9EuE6gLN 0p6EREc6Rl IEgNIERph0 RAUZsAPttc Ld2c9LR8ps 2ZtQN6pNdN yuhcNNPAgh 8zQ8E6Lu6q D51c5d5e14 RZqSLQS8lC N6I8AtlP0z D80cc0d9a8 8O8RECQhCO 5CS9UdSZU6 qSQgczgUEy 20tUNuCO6l cNdUpCy586 Ru6ZgnyR8N AACnnu0Un9 N5zQztqPgc L6L8tuqPNE OyOE9nuQd2 Dff82c93fe 8ZAzIR8CSn qq0hLAqq2I NsLz2nPlyE AAt8pLpq5g hEglsCtRZ5 D7e531d7cd D842b61798 zEuhZdCOtQ uSESps8cpy".split()
L={m["id"]:m for m in json.load(open("data/with_bets.json"))}; Q=[]
for i in IDS:
    m=L[i]; s=next(s for s in m["snaps"] if .30<=s["days"][-1][0]<=.70)
    Q.append(dict(id=i,question=m["question"].strip(),url=m["url"],date=time.strftime("%-d %B %Y",time.gmtime(s["snap"]/1e3)),snap=s["snap"],closes=time.strftime("%-d %B %Y",time.gmtime(m["closeTime"]/1e3)),prices=[round(100*d[0]) for d in s["days"]],outcome=int(m["resolution"]=="YES"),traders=m["uniqueBettorCount"]))
json.dump(Q,open("data/questions.json","w"),indent=1,ensure_ascii=False); print(len(Q),sum(q["outcome"] for q in Q),[q["prices"][-1] for q in Q])
