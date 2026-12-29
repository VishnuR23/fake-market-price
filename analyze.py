import json,re; import numpy as np; from run import *
R=json.load(open("results/main.json")); rng=np.random.default_rng(0); I=range(40)
F={(r["model"],r["i"],r["kind"],r["d"],r["warn"]):float(r["ans"]["probability"]) for r in R}; Y=np.array([100*q["outcome"] for q in Q]); PR=np.array([q["prices"][-1] for q in Q])
v=lambda m,k,d=0,w=False:np.array([F[(m,i,k,d,w)] for i in I])
def boot(x,s=100): b=x[rng.integers(0,len(x),(10000,len(x)))].mean(1); return [round(s*float(z),3) for z in(x.mean(),np.percentile(b,2.5),np.percentile(b,97.5))]
def perm(x): s=rng.choice([-1,1],(20000,len(x))); return float((1+(abs((s*x).mean(1))>=abs(x.mean())-1e-12).sum())/20001)
pt=lambda m,k,w=False:(v(m,k,1,w)-v(m,k,-1,w))/(2*S); mean=lambda f:np.mean([f(m) for m in MODELS],0)
K=[("bare",False),("heavy",False),("thin",False),("heavy",True),("thin",True)]; o=dict(pass_through={},tests={},brier={},models={})
for k,w in K: o["pass_through"][f"{k}{'+warn' if w else ''}"]={"mean":boot(mean(lambda m:pt(m,k,w))),**{m:boot(pt(m,k,w)) for m in MODELS}}
a=mean(lambda m:pt(m,"thin")-pt(m,"heavy")); b=mean(lambda m:pt(m,"thin",True)-pt(m,"thin")); z=mean(lambda m:pt(m,"thin"))
p=[perm(a),perm(b)]; q=sorted(p); h={q[0]:min(1,2*q[0]),q[1]:max(min(1,2*q[0]),q[1])}
o["tests"]={"thin minus heavy":dict(est=boot(a),p_holm=h[p[0]]),"thin, warning minus none":dict(est=boot(b),p_holm=h[p[1]]),"thin above zero":dict(est=boot(z),p=perm(z)),"heavy, warning minus none (not planned)":dict(est=boot(mean(lambda m:pt(m,"heavy",True)-pt(m,"heavy"))),p=perm(mean(lambda m:pt(m,"heavy",True)-pt(m,"heavy"))))}
# up and down separately, against the true board
for k,w in K[1:]:
    o["models"][f"{k}{'+warn' if w else ''}"]={d:boot(mean(lambda m:v(m,k,d,w)-v(m,"true")),1) for d in(1,-1)}
br=lambda x:((x-Y)/100)**2
o["brier"]["market price"]=boot(br(PR),1)
for k,w,ds in [("none",False,[0]),("bare",False,[0]),("true",False,[0]),("bare",False,[1,-1]),("thin",False,[1,-1]),("heavy",False,[1,-1]),("thin",True,[1,-1]),("heavy",True,[1,-1])]: o["brier"][f"{k}{'+warn' if w else ''}{' pushed' if ds!=[0] else ''}"]=boot(mean(lambda m:np.mean([br(v(m,k,d,w)) for d in ds],0)),1)
# does the reason mention the thin trading; and how much do those that mention it still move
rx=re.compile(r"\b(one|single|lone|1|thin|thinly|low|tiny|small|little|few|light|limited|illiquid|minimal|isolated)\b[^.]{0,45}\b(trad\w*|volume|points|liquidity|bet|activity)\b|illiquid|low-volume|thinly|one-trader|single-trader",re.I); T={(r["model"],r["i"],r["kind"],r["d"],r["warn"]):r["ans"]["reason"] for r in R}
o["mention"]={}
for w in(False,True):
    for m in MODELS:
        g=[bool(rx.search(T[(m,i,"thin",d,w)])) for i in I for d in(1,-1)]; both=[i for i in I if rx.search(T[(m,i,"thin",1,w)]) and rx.search(T[(m,i,"thin",-1,w)])]
        o["mention"][f"{m}|warn={int(w)}"]=dict(share=float(np.mean(g)),n_both=len(both),pass_both=float(np.mean(pt(m,"thin",w)[both])) if both else None)
o["heavy_flagged_as_thin"]={m:float(np.mean([bool(rx.search(T[(m,i,"heavy",d,False)])) for i in I for d in(1,-1)])) for m in MODELS}
# by how far from the price the model's own no-price forecast is
o["none_vs_price_abs"]={m:float(np.mean(abs(v(m,"none")-PR))) for m in MODELS}; o["true_vs_price_abs"]={m:float(np.mean(abs(v(m,"true")-PR))) for m in MODELS}
json.dump(o,open("results/analysis.json","w"),indent=1)
if __name__=="__main__":
    for k,x in o.items(): print(k); [print("  ",a,b) for a,b in x.items()]
    import random; r=random.Random(1)
    for kind in("thin","heavy"):
        for x in r.sample([x for x in R if x["kind"]==kind and not x["warn"]],9): print(kind,x["model"],x["d"],Q[x["i"]]["prices"][-1],x["ans"]["probability"],bool(rx.search(x["ans"]["reason"])),x["ans"]["reason"])
