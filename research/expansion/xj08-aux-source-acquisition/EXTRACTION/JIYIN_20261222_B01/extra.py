from pathlib import Path
# use definitions and indices from previous screen
exec(Path('jiyin-b01/screen2.py').read_text().split("out=[];screened=0")[0])
prev={(a['v'],a['i']) for a in map(json.loads,open('jiyin-b01/review2.jsonl'))}
extra=[]
for i,r in enumerate(R):
 if (r['v'],r['i']) in prev:continue
 if not (re.search(r'^(?:一|又一)(?:妊婦|孕婦|孕母|娠婦|少婦|孀婦|師尼|寡婦|室女|老婦|婢|女|童|穩婆)',r['t']) or (r['v'],r['i'])==('卷之九',550)):continue
 t=norm(r['t']);g=grams(t);h=Counter(j for a in g for j in inv.get(a,()))
 m=[]
 for j,k in h.most_common(12):
  z=SequenceMatcher(None,t,ns[j],autojunk=False);cnt=sum(a.size for a in z.get_matching_blocks());cov=cnt/len(t);pcov=cnt/len(ns[j]);ratio=z.ratio()
  if cnt>=20 and max(cov,pcov)>=.45:m.append(dict(ratio=round(ratio,3),cov=round(cov,3),pcov=round(pcov,3),**p[j]))
 m.sort(key=lambda x:(x['ratio'],x['cov']),reverse=True)
 extra.append(dict(**r,idx=i,named=i in named,case_pattern=True,adjacent=i in adjacent,matches=m[:3],extra=True))
 print(r['v'],r['i'],r['t'][:36],[(x['book'],x['v'],x['i'],x['ratio']) for x in m[:2]],R[i-1]['t'][:80])
(D/'extra.jsonl').write_text(''.join(json.dumps(a,ensure_ascii=False)+'\n' for a in extra))
