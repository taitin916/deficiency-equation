import csv, json, os, collections, math
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=os.path.expanduser('~/workspace/your_files')
TH=[0,0.01,0.1,1,5,10,25,50,67,90]
cases=[]
def add(problem,family,instance,equation,delta_pct,correct,ops,ref,source):
    cases.append(dict(problem=problem,family=family,instance=str(instance),equation=equation,
      deficiency_pct=round(float(delta_pct),6),correct=str(correct),ops=ops,reference_ops=ref,source=source))
# SAT/UNSAT from deficiency-001 cases; harmonized bounded effort deficiency 1-ref/ops, wrong=100
for r in csv.DictReader(open(f'{SRC}/deficiency-001-archive-20261222/experiments/cases.csv',encoding='utf-8')):
    if r['problem'] not in ('SAT','UNSAT'): continue
    ops=float(r['ops']); ref=float(r['reference_ops'])
    d=100.0 if r['correct']!='True' else max(0.0,(1-ref/ops)*100 if ops>0 else 0)
    add(r['problem'],r['family'],r['instance'],r['equation'],d,r['correct'],r['ops'],r['reference_ops'],'deficiency-001-archive cases.csv')
# TSP value deficiency
for r in csv.DictReader(open(f'{SRC}/deficiency-tsp-20261222/experiments/results.csv',encoding='utf-8')):
    add('TSP',r['tier']+'/'+r['family'],r['fingerprint'],r['equation'],float(r['deficiency_pct']),'True',r['ops'],r['exact_ops'],'deficiency-tsp results.csv')
# knapsack/subset value deficiency
for r in csv.DictReader(open(f'{SRC}/deficiency-knapsack-20261222/experiments/results.csv',encoding='utf-8')):
    add('knapsack' if r['problem']=='knapsack' else 'subset-sum',r['family'],r['case_id'],r['equation'],float(r['deficiency'])*100,'True',r['effort'],r['exact_effort'],'deficiency-knapsack results.csv')
# colouring/cover/sudoku bounded effort deficiency already recorded
for r in csv.DictReader(open(f'{SRC}/deficiency-colouring-cover-20261222/experiments/results.csv',encoding='utf-8')):
    add(r['problem'],r['family'],r['instance'],r['method'],float(r['deficiency_percent']),r['correct'],r['ops'],r['best_ops'],'deficiency-colouring-cover results.csv')

problems=['SAT','UNSAT','TSP','knapsack','subset-sum','colouring','exact-cover','sudoku']
summary={}
for p in problems:
    rows=[c for c in cases if c['problem']==p]
    summary[p]={'cases':len(rows),'thresholds':{}}
    for t in TH:
        s=sum(c['deficiency_pct']<=t+1e-12 for c in rows)
        summary[p]['thresholds'][str(t)]={'success':s,'failure':len(rows)-s,'success_rate_pct':round(100*s/len(rows),3) if rows else 0}
# equation retention per threshold: equations (problem+equation) with >=50% success
eq=collections.defaultdict(list)
for c in cases: eq[(c['problem'],c['equation'])].append(c)
retained={}
for t in TH:
    lst=[]
    for (p,e),rows in sorted(eq.items()):
        s=sum(c['deficiency_pct']<=t+1e-12 for c in rows)
        if rows and s/len(rows)>=0.5:
            lst.append(dict(problem=p,equation=e,cases=len(rows),success=s,success_rate_pct=round(100*s/len(rows),2)))
    retained[str(t)]=lst

os.makedirs(f'{ROOT}/data',exist_ok=True); os.makedirs(f'{ROOT}/archive',exist_ok=True); os.makedirs(f'{ROOT}/figures',exist_ok=True)
with open(f'{ROOT}/data/cases.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(cases[0].keys())); w.writeheader(); w.writerows(cases)
with open(f'{ROOT}/experiments/summary.json','w',encoding='utf-8') as f: json.dump({'thresholds_pct':TH,'total_cases':len(cases),'problems':summary,'retained_equations':retained},f,ensure_ascii=False,indent=2)
with open(f'{ROOT}/experiments/sweep.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f); w.writerow(['problem','cases']+[f'success_le_{t}pct' for t in TH]+[f'rate_le_{t}pct' for t in TH])
    for p in problems:
        w.writerow([p,summary[p]['cases']]+[summary[p]['thresholds'][str(t)]['success'] for t in TH]+[summary[p]['thresholds'][str(t)]['success_rate_pct'] for t in TH])
# success/failure archives at each threshold (case ids = row index)
for name,cond in [('success',lambda c,t:c['deficiency_pct']<=t+1e-12),('failure',lambda c,t:c['deficiency_pct']>t+1e-12)]:
    with open(f'{ROOT}/archive/{name}-archive.csv','w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['threshold_pct','problem','family','instance','equation','deficiency_pct'])
        for t in TH:
            for c in cases:
                if cond(c,t): w.writerow([t,c['problem'],c['family'],c['instance'],c['equation'],c['deficiency_pct']])
# graphs
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
x=[t+0.003 for t in TH]
plt.figure(figsize=(10,6))
for p in problems:
    y=[summary[p]['thresholds'][str(t)]['success_rate_pct'] for t in TH]
    plt.plot(x,y,marker='o',label=p)
plt.xscale('log'); plt.xticks(x,[str(t) for t in TH]); plt.xlabel('Allowed deficiency threshold (%)'); plt.ylabel('Success rate (%)')
plt.title('Success rate by allowed deficiency threshold'); plt.grid(alpha=.3); plt.legend(ncol=2); plt.tight_layout()
plt.savefig(f'{ROOT}/figures/success-rate-by-threshold.png',dpi=160); plt.close()
import numpy as np
M=np.array([[summary[p]['thresholds'][str(t)]['success_rate_pct'] for t in TH] for p in problems])
plt.figure(figsize=(10,5.5)); im=plt.imshow(M,aspect='auto',vmin=0,vmax=100,cmap='viridis')
plt.xticks(range(len(TH)),[str(t) for t in TH]); plt.yticks(range(len(problems)),problems)
plt.xlabel('Allowed deficiency threshold (%)'); plt.title('Success rate (%) — problem × threshold'); plt.colorbar(im)
for i in range(len(problems)):
    for j in range(len(TH)): plt.text(j,i,f'{M[i,j]:.0f}',ha='center',va='center',fontsize=7,color='white')
plt.tight_layout(); plt.savefig(f'{ROOT}/figures/heatmap-problem-threshold.png',dpi=160); plt.close()
print(len(cases), {p:summary[p]['cases'] for p in problems})
for p in problems: print(p,[summary[p]['thresholds'][str(t)]['success_rate_pct'] for t in TH])
