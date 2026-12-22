exec(open('follow-b05/screen.py').read().split('results=[]')[0])
R=list(map(json.loads,open(D/'review.jsonl')))
wanted={'shen':{('卷上',227),('卷上',248),('卷下',97)},'shenjian':{('卷上',294),('沈氏女科輯要箋硫卷中',20),('沈氏女科輯要箋硫卷中',194),('沈氏女科輯要箋硫卷中',195),('沈氏女科輯要箋硫卷中',229)},'zisheng':{('卷三',36),('卷四',48),('卷四',62),('卷六',118),('卷六',157)},'lenglu':{('卷三',43)}}
for k,w in wanted.items():
 for i,r in enumerate(parse(D/(k+'.html'))):
  if (r['v'],r['i']) in w:
   R.append(dict(**r,key=k,book={'shen':'沈氏女科輯要','shenjian':'沈氏女科輯要箋疏','zisheng':'資生集','lenglu':'冷廬醫話'}[k],idx=i,named=True,case_pattern=False,adjacent=False,matches=[],review_added=True))
assert len(R)==44
(D/'fullreview.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in R))
