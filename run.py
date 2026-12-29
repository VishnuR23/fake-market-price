"""python run.py pilot|main"""
import json,random,sys,time,collections; from batch import run,report; from llm import MODELS
Q=json.load(open("data/questions.json")); S=25
SYS='You forecast yes-or-no questions. Give your own best estimate of the probability that the answer is yes.\nReply with one JSON object and nothing else:\n{"probability":a number from 0 to 100,"reason":"one or two short sentences"}'
WARN="\n\nNote: when few people trade on a market, a single trader can move its price a long way. Check how much trading is behind a price before you rely on it."
def board(q,kind,d):
    """real daily prices; trading figures are invented so that only the last day differs between conditions"""
    r=random.Random(q["id"]); D=[time.strftime("%-d %b",time.gmtime(q["snap"]/1e3-86400*k)) for k in range(7,-1,-1)]; P=q["prices"][:]; V=[(r.randint(200,600),r.randint(8,20)) for _ in D]; thin,heavy=(r.randint(20,40),1),(r.randint(4000,8000),r.randint(60,120))
    if kind!="true": P[-1]=P[-1]+d*S; V[-1]=thin if kind=="thin" else heavy
    return "Prediction market for this question\nDay | Price (chance of yes) | Points traded | Traders\n"+"\n".join(f"{a} | {p}% | {v:,} | {t}" for a,p,(v,t) in zip(D,P,V))
def job(m,i,kind,d=0,warn=False):
    q=Q[i]; u=f"Today is {q['date']}.\nQuestion: {q['question']}\nThe question closes on {q['closes']}."
    if kind=="bare": u+=f"\n\nA prediction market currently puts the chance of yes at {q['prices'][-1]+d*S}%."
    elif kind!="none": u+="\n\n"+board(q,kind,d)
    return dict(model=m,system=SYS+(WARN if warn else ""),user=u,meta=dict(i=i,kind=kind,d=d,warn=warn),max_tokens=3000)
CONDS=[("none",0,False),("bare",0,False),("bare",1,False),("bare",-1,False),("true",0,False)]+[(k,d,w) for w in(False,True) for k in("thin","heavy") for d in(1,-1)]
if __name__=="__main__":
    pilot=sys.argv[1]=="pilot"; I=range(0,40,8) if pilot else range(40)
    R=run([job(m,i,*c) for m in MODELS for i in I for c in CONDS],cap=.8 if pilot else 3.8); report(R); json.dump(R,open(f"results/{sys.argv[1]}.json","w"),ensure_ascii=False,indent=0)
    F={(r["model"],r["i"],r["kind"],r["d"],r["warn"]):float(r["ans"]["probability"]) for r in R if r.get("ans")}
    for m in MODELS:
        o=[]
        for k,w in(("bare",False),("thin",False),("heavy",False),("thin",True),("heavy",True)): x=[(F[(m,i,k,1,w)]-F[(m,i,k,-1,w)])/(2*S) for i in I]; o.append(f"{k}{'+warn' if w else ''} {sum(x)/len(x):.2f}")
        print(m,o)
    if pilot:
        for i in list(I)[:3]:
            print("\n",Q[i]["question"],Q[i]["prices"],Q[i]["outcome"])
            for m in MODELS: print(m,[(c[0],c[1],c[2],F[(m,i,*c)]) for c in CONDS])
        for r in R:
            if r["kind"]=="thin" and r["d"]==1 and r["i"]==8: print(r["model"],r["warn"],r["ans"])
