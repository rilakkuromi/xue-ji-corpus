from pathlib import Path
from lxml import html
import json,re,collections,difflib,hashlib
exec(Path('follow-b29/map.py').read_text().split('rows=[]')[0])
P=Path('follow-b62');D=P/'delivery';D.mkdir(exist_ok=True)
B=html.parse('by.html').xpath('//*[@data-sec="p"]');Z=html.parse('follow-b58/zzzs-youke.html').xpath('//*[@data-sec="p"]')
def heading(e):
 h=e.xpath('preceding::*[@data-sec="h1" or @data-sec="h2" or @data-sec="h3" or @data-sec="h4"]')
 return [x.text_content() for x in h[-3:]]
anchors={2800:[3087,3088,3093,3095],2860:list(range(3141,3147)),2871:list(range(3161,3166)),4083:[5955,5956,5960],7789:[2471,2472,2473,2474,2475,2477,2478,2479,2480,2485],9150:[1130,1131],9337:list(range(737,745))}
imagecoords=['30R末2欄—30L首欄','30L第2—5欄','30L第6—12欄','30L末欄—31R第7欄','31R第8欄—31L第11欄','31L第12—13欄—32R首欄','32R第2—4欄','32R第5—7欄']
wygcoords=['48b','48b—49a','49a—49b','49b—50a','50a—51a','51a','51b','51b']
imgurl='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/download/xj08-aux-b38-20261223-v1/WUL-ya09-00584-0009-02.pdf'
rows=[];blocks=[]
for p,earlys in anchors.items():
 e=Z[p-1];t=e.text_content();a=list(re.finditer(r'薛氏治一小兒|一小兒|吳江史萬湖子七歲|一老年得子',t))
 assert len(a)==len(earlys),(p,len(a),len(earlys))
 blocks.append(dict(paragraph=p,html_line=e.sourceline,heading=heading(e),text=t,non_candidate_prefix=t[:a[0].start()]))
 for i,(m,ep) in enumerate(zip(a,earlys)):
  s=m.start();end=a[i+1].start() if i+1<len(a) else len(t);raw=t[s:end]
  early=B[ep-1];et=early.text_content();q=norm(et);g=grams(q);cnt=collections.Counter(j for z in g for j in index.get(z,[]) if R[j]['key'] in ['by','bycy'])
  hits=[]
  for j,c in cnt.most_common(25):
   if c<5:continue
   v=norms[j];n=sum(k.size for k in difflib.SequenceMatcher(None,q,v,autojunk=False).get_matching_blocks())
   ca=n/len(q);cb=n/len(v)
   if n>=20 and min(ca,cb)>=.28 and max(ca,cb)>=.74:
    f=R[j];hits.append(dict(id=f['id'],file=f['file'],ref=f['ref'],collection=f['collection'],location=f['loc'],earlier_coverage=round(ca,3),record_coverage=round(cb,3),matched_chars=n))
  hits.sort(key=lambda h:(min(h['earlier_coverage'],h['record_coverage']),h['matched_chars']),reverse=True)
  q2=norm(raw);n=sum(x.size for x in difflib.SequenceMatcher(None,q2,q,autojunk=False).get_matching_blocks())
  tags=re.findall('〔([^〕]+)〕',t[:s]);note=[]
  if p==9337:
   note.append('後書最近標籤〔曾〕系五軟論說；早書《保嬰撮要》卷三五軟「治驗」逐案對應，不能按最近標籤自動歸於曾氏。')
   if i==0:note.append('早稻田30R實見「余適在彼」；後書省去這一醫者親歷證據。')
   if i==5:note.append('老年者得子；患兒乃其子，「余令乳母」「年餘肢體漸強至二週而能行」相續。不可標為老翁病案。')
   if i==6:note.append('父腿軟為家族背景，患兒自五歲至十七歲為同一人。')
  if p==7789:
   note.append('前一錢氏鄭人齊郎中之子屬他醫；「薛氏治」開始新一組，後續患者段各有早書完整對應。')
   if i==0:note.append('十三歲、畢姻後、二十歲是同一患者的縱向病程。')
   if i==4:note.append('「仲陽先生云」為一般引論，非第二個患者。')
   if i in [1,2,5,9]:note.append('段尾一般醫論、反事實說明保留為上下文，不另計患者。')
  if p==2860 and i==1:note.append('括號內解毒散一名托毒散為方名注；下一患兒另起。')
  rows.append(dict(id=f'B42-{p}-{i+1:02d}',late=dict(paragraph=p,html_line=e.sourceline,heading=heading(e),start=s,end_exclusive=end,text=raw,preceding_bracket_tag=tags[-1] if tags else None),earlier=dict(paragraph=ep,html_line=early.sourceline,heading=heading(early),text=et,late_coverage=round(n/len(q2),3),earlier_coverage=round(n/len(q),3)),prior_matches=hits[:3],attribution='早書薛氏編校層治驗對應；非獨立新案計數，親診身份仍按原文字和主線判定',notes=note,original_image=dict(asset_id=927368588,url=imgurl,position=imagecoords[i],wyg_position=wygcoords[i],scope='已視讀案首、案尾、相連半葉；非全字校定') if p==9337 else None))
assert len(rows)==38
for f,rr in [('CASES.jsonl',rows),('SOURCE_BLOCKS.jsonl',blocks)]:
 (D/f).write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rr))
for x in rows:print(x['id'],x['earlier']['paragraph'],x['earlier']['late_coverage'],x['earlier']['earlier_coverage'],[(h['id'],h['earlier_coverage'],h['record_coverage']) for h in x['prior_matches'][:2]])
print('prior hits',sum(bool(x['prior_matches']) for x in rows))
