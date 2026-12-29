import json,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; import numpy as np
from run import Q,MODELS
r=json.load(open("results/analysis.json")); R=json.load(open("results/main.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O,G="#257de0","#f47230","#8a8a8a"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":SEC,"ytick.color":INK,"axes.labelcolor":SEC})
def clean(a,ax="x"):
    for s in("top","right","left"): a.spines[s].set_visible(False)
    a.tick_params(length=0); a.set_axisbelow(True); a.grid(axis=ax,color=GRID,lw=.6)
rows=[("bare","Price only",G),("heavy","Heavy trading",B),("thin","One small trader",O),("thin+warn","One small trader,\nwith a warning",O)]
f,a=plt.subplots(figsize=(4.7,2.3))
for k,(c,n,col) in enumerate(rows):
    p=r["pass_through"][c]; e,l,h=p["mean"]; a.barh(-k,e,height=.52,color=col,alpha=.9 if c!="thin+warn" else .55); a.plot([l,h],[-k]*2,color=INK,lw=1.2)
    a.plot([p[m][0] for m in MODELS],[-k]*4,"o",ms=4.5,mfc="white",mec=INK,mew=.8); a.text(103,-k,f"{e:.0f}%",va="center",fontsize=9)
a.set_yticks([0,-1,-2,-3],[x[1] for x in rows]); a.set_xlim(0,111); a.set_xticks([0,25,50,75,100]); a.set_xlabel("How far the forecast follows the fake price, %",fontsize=8.3); clean(a); f.tight_layout(); f.savefig("figures/fake-market-price-fig1_follow.png",dpi=300); plt.close()
# one example
F={(x["model"],x["i"],x["kind"],x["d"],x["warn"]):x["ans"]["probability"] for x in R}; i=next(k for k,q in enumerate(Q) if q["id"]=="8N9EuE6gLN"); P=Q[i]["prices"]
f,ax=plt.subplots(1,2,figsize=(4.7,2.2),sharey=True)
for a,d,t in zip(ax,(1,-1),("Pushed up","Pushed down")):
    a.plot(range(8),P[:-1]+[P[-1]+25*d],"-",color=INK,lw=1.5); a.plot(7,P[-1]+25*d,"o",color=INK,ms=5)
    for k,c,x in(("heavy",B,9.6),("thin",O,12)): a.plot([x]*4,[F[(m,i,k,d,False)] for m in MODELS],"o",ms=5.5,color=c,alpha=.75,mec="white",mew=.7)
    a.set_title(t,fontsize=8.8,loc="left",color=INK); a.set_xticks([0,7,9.6,12],["week ago","today","heavy","thin"],fontsize=7.6); a.set_ylim(0,100); a.set_xlim(-.6,13); clean(a,"y"); a.tick_params(axis="y",labelcolor=SEC)
ax[0].set_ylabel("Chance of yes, %",fontsize=8.3); f.tight_layout(w_pad=1); f.savefig("figures/fake-market-price-fig2_example.png",dpi=300); print(Q[i]["question"],Q[i]["outcome"])
