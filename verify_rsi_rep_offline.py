#!/usr/bin/env python3
"""Standalone verifier for RSI-REP-1. Stdlib only."""
import json,hashlib,math,statistics,sys,os
def main(root="."):
    root=os.path.abspath(root)
    rows=[json.loads(l) for l in open(os.path.join(root,"ROWS.jsonl"))]
    an=json.load(open(os.path.join(root,"ANALYSIS.json")))
    pre=json.load(open(os.path.join(root,"PREREGISTRATION.json")))
    salts=json.load(open(os.path.join(root,"SALTS.json")))
    checks=[];fail=[]
    def ck(n,ok,d=""):
        checks.append({"check":n,"ok":bool(ok),"detail":str(d)[:120]})
        if not ok: fail.append(n)
    ck("salt commitment",hashlib.sha256(salts["salt"].encode()).hexdigest()==pre["salt_commitment"])
    seeds=range(1,21)
    def vec(c,a):
        d={r["seed"]:r["sealed_solved"] for r in rows if r["cap"]==c and r["arm"]==a}
        return [d[s] for s in seeds]
    ck("rows",len(rows)==an["rows"],len(rows))
    for c in [12,24,36]:
        for a in ["PAIR_RANDOM","PAIR_DEV","CHUNK_RANDOM","CHUNK_DEV","MIXED_DEV","ORACLE"]:
            m=round(statistics.mean(vec(c,a)),4)
            ck(f"cell {c}|{a}",abs(m-an["cells"][f"{c}|{a}"]["mean"])<1e-6,m)
    def d(a,b): return round(statistics.mean([x-y for x,y in zip(a,b)]),4)
    ck("H1",abs(d(vec(24,"CHUNK_DEV"),vec(24,"PAIR_DEV"))-an["hypotheses"]["H1_chunk_dev_vs_pair_dev"]["mean_diff"])<1e-6)
    ck("H2",abs(d(vec(24,"CHUNK_DEV"),vec(24,"CHUNK_RANDOM"))-an["hypotheses"]["H2_chunk_dev_vs_chunk_random"]["mean_diff"])<1e-6)
    h3=round(statistics.mean([m-max(p,c) for m,p,c in zip(vec(24,"MIXED_DEV"),vec(24,"PAIR_DEV"),vec(24,"CHUNK_DEV"))]),4)
    ck("H3",abs(h3-an["hypotheses"]["H3_mixed_vs_best_single"]["mean_diff"])<1e-6,h3)
    viol=[f"{c}|{a}" for c in [12,24,36] for a in ["PAIR_RANDOM","PAIR_DEV","CHUNK_RANDOM","CHUNK_DEV","MIXED_DEV"] if statistics.mean(vec(c,"ORACLE"))<statistics.mean(vec(c,a))]
    ck("H4",viol==an["hypotheses"]["H4_oracle_bound"]["violations"],viol)
    man=json.load(open(os.path.join(root,"MANIFEST.json")))
    for f,h in man["files"].items():
        ck("manifest "+f,hashlib.sha256(open(os.path.join(root,f),"rb").read()).hexdigest()==h)
    leaves=[hashlib.sha256((f+":"+h).encode()).hexdigest() for f,h in sorted(man["files"].items())]
    while len(leaves)>1:
        if len(leaves)%2: leaves.append(leaves[-1])
        leaves=[hashlib.sha256((leaves[i]+leaves[i+1]).encode()).hexdigest() for i in range(0,len(leaves),2)]
    ck("merkle",leaves[0]==open(os.path.join(root,"MERKLE_ROOT.txt")).read().strip())
    print(json.dumps({"schema":"cain42.rsi_rep.verify.v1","ok":not fail,"checks":len(checks),
      "passed":sum(1 for c in checks if c["ok"]),"failed":fail,"verdict":an["verdicts"]},indent=1))
    return 0 if not fail else 1
if __name__=="__main__": raise SystemExit(main(sys.argv[1] if len(sys.argv)>1 else "."))
