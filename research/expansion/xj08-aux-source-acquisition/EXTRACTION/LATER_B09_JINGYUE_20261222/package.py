import json, pathlib, urllib.parse, hashlib
from collections import Counter
D=pathlib.Path('deliver')
def get(p):return [json.loads(l) for l in open(p)]
def write(name,xs):
    (D/name).write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in xs))
def shards(name,rows,n=20):
    for k in range(0,len(rows),n):write(f'{name}_{k//n+1:02d}.jsonl',rows[k:k+n])
s=get('selected.jsonl')
for x in s:
    marker=x.pop('marker_paragraph') or ''
    x['marker_tail']=marker[-40:]
    x['marker_head']=marker[:40]
    x['source_status']='SOURCE_PARAGRAPH_UNMODIFIED; not a verified case count'
shards('PASSAGES',s,20)
e=get('EARLY_RECALL.jsonl');a=get('secondary.jsonl')
out=[]
for p,q in zip(e,a):
    assert p['id']==q['anchor_id']
    w=p['recall'];z=q['matches']
    strong=lambda x:x['coverage']>=.7 and x['density']>=.65
    strong2=lambda x:x['cov']>=.7 and x['density']>=.65
    for m in z:
        m['source_url']='https://jicheng.tw/tcm/book/'+urllib.parse.quote(m['book'])+'/index.html'
    bestw=sorted(w,key=lambda x:(strong(x),x['coverage']*x['density']),reverse=True)[:1]
    bestz=sorted(z,key=lambda x:(strong2(x),x['cov']*x['density']),reverse=True)[:1]
    out.append({'id':p['id'],'WYG_strong':any(map(strong,w)),'early_electronic_strong':any(map(strong2,z)),'WYG_best':bestw,'early_electronic_best':bestz,'status':'similarity recall only; not case identity or authorship proof'})
shards('EARLY_BRIDGE',out,15)
rows=[(9,46,'108–109','p108 起「薛按曰四明有屠壽卿者」，p109案末「至數劑而愈」；四庫早本卷75同案，有辛丑孟夏等較完整時間。','XUE_ATTRIBUTED_PARALLEL'),
(10,46,'110–111','「鄰人蘇子遇之內左手指患疔」，末見薛按；與早本卷75高相似，非新增認定。','XUE_ATTRIBUTED_PARALLEL'),
(22,46,'133–134','p133第6欄起「一婦人於癸卯冬失物發怒」；p134第7欄末「薛按」。早本卷75同位置。','XUE_ATTRIBUTED_PARALLEL'),
(64,47,'29–31','p29第4欄「愚按薛氏所治耳證」是作者綜述；第8欄「予嘗治一儒者」開始另一患者；p31第4欄末小字「新按」。電子本末作（薛按），原圖否證，患者為張景岳新按，不能歸薛己。','JINGYUE_NEW_CASE_EXCLUDE_XUE'),
(69,47,'53–54','p53第6欄「操江張恒山」，p54第3欄結「至三月餘方瘥」；下一表甥另案；兩案共見p55薛按，早本卷74高相似。','XUE_ATTRIBUTED_PARALLEL'),
(70,47,'54–55','p54第4欄「表甥居富」另起；p55第4欄末「薛按」。早本卷74同案。','XUE_ATTRIBUTED_PARALLEL'),
(101,47,'102–105','王時衡妻案先結薛按（p102），魏生為後續新段之一，三段共同以p105小字「新按」收尾。保留原文，排除薛氏署名。','JINGYUE_NEW_CASE_EXCLUDE_XUE'),
(102,47,'102–105','同組陳姓男子是另案；與魏生、茅姓共同受「新按」結尾標記，不可用電子本誤植薛按歸薛。','JINGYUE_NEW_CASE_EXCLUDE_XUE'),
(103,47,'102–105','茅姓膏粱子第三案，p105第3欄末小字「新按」，電子本誤寫薛按。','JINGYUE_NEW_CASE_EXCLUDE_XUE')]
write('IMAGE_VERIFIED.jsonl',[dict(id=s[i-1]['id'],witness=f'CADAL060554{9 if v==46 else 10:02d}.djvu' if False else ('CADAL06055409.djvu' if v==46 else 'CADAL06055410.djvu'),physical_page=p,observation=obs,status=status,original_unchanged=True) for i,v,p,obs,status in rows])
# source selection code + search metrics
import shutil
for f in ['screen.py','collect.py','bridge.py','secondary.py','package.py','stats.json']:shutil.copyfile(f,D/f)
print(len(s),sum(len(x['source_paragraph']) for x in s),Counter((x['WYG_strong'],x['early_electronic_strong']) for x in out))
print('files',len(list(D.iterdir())),max(p.stat().st_size for p in D.iterdir()))
