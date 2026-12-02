import json,glob,os,csv,collections
probs=[json.loads(l) for l in open('kolang/kolangeval.jsonl')]
info={p['task_id']:p for p in probs}
runs={}  # run name -> {task: [ok, ...]}（試行ごと。trial のない古い行は 1 回分）
for f in sorted(glob.glob('results/**/*.jsonl',recursive=True)):
    rows=[json.loads(l) for l in open(f) if l.strip()]
    if not rows: continue
    name=os.path.relpath(f,'results')[:-6].replace('kolangeval_','').replace('/','__')
    d={}
    for r in rows:
        d.setdefault(r['task_id'],[]).append(bool((r.get('doctest') or {}).get('ok')))
    runs[name]=d
names=list(runs)
def mean(v): return sum(v)/len(v)
def rate(t,sel):
    # 実行（ファイル）ごとの合格率（試行の平均）を足して、実行の数で割る。試行の多い実行が重くならないようにする
    v=[mean(runs[n][t]) for n in sel if t in runs[n]]
    return (sum(v),len(v))
def new_diff(r):
    return 1 if r>=0.95 else 2 if r>=0.85 else 3 if r>=0.7 else 4 if r>=0.5 else 5
out='results/difficulty_analysis.csv'
with open(out,'w',newline='',encoding='utf-8-sig') as fh:
    w=csv.writer(fh)
    w.writerow(['task_id','entry_point','difficulty_old','pylike_ratio','runs','passes','pass_rate','h45_pass_rate','h55_pass_rate','new_difficulty','diff_change']+names)
    for p in probs:
        t=p['task_id']
        a,n=rate(t,names)
        h4=rate(t,[x for x in names if 'haiku-4.5' in x]); h5=rate(t,[x for x in names if 'haiku-5.5' in x])
        r=a/n if n else ''
        nd=new_diff(r) if n else ''
        od=p.get('difficulty','')
        w.writerow([t,p['entry_point'],od,p.get('pylike_ratio',''),n,(int(a) if a==int(a) else round(a,3)) if n else '',f'{r:.3f}' if n else '',
            f'{h4[0]/h4[1]:.3f}' if h4[1] else '',f'{h5[0]/h5[1]:.3f}' if h5[1] else '',nd,
            (nd-int(od)) if n and od else '']+[('' if t not in runs[x] else (int(runs[x][t][0]) if len(runs[x][t])==1 else f'{mean(runs[x][t]):.3f}')) for x in names])
print(len(names),names)
rows=list(csv.DictReader(open(out,encoding='utf-8-sig')))
c=collections.Counter((r['difficulty_old'],r['new_difficulty']) for r in rows)
for k in sorted(c):print(k,c[k])
