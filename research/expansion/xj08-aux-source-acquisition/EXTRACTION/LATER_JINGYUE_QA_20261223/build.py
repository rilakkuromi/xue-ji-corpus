import json,glob,hashlib,zipfile,re
from pathlib import Path
from lxml import html
P={int(r['id'].split('-')[-1]):r for f in glob.glob('follow-b09/late/deliver/PASSAGES*.jsonl') for r in map(json.loads,open(f))}
D=Path('follow-b15/jy_ready');D.mkdir(exist_ok=True)
def load_e(k):
 f=Path(k+'.html');b=f.read_bytes();r=html.fromstring(b).xpath('//main')[0];v='';h='';i=0;out={}
 for e in r:
  q=e.get('data-sec');t=e.text_content()
  if q=='h1':v=t;i=0
  elif q in ('h2','h3','h4'):h=t
  elif q=='p':
   i+=1;out[(v,i)]=dict(work={'xf':'外科心法','ll':'外科理例'}[k],source_url='https://jicheng.tw/tcm/book/'+{'xf':'外科心法','ll':'外科理例'}[k]+'/index.html',sha256=hashlib.sha256(b).hexdigest(),volume=v,paragraph=i,html_line=e.sourceline,heading=h,source_paragraph=t)
 return out
E={k:load_e(k) for k in ['xf','ll']}
Z=zipfile.ZipFile('follow-b04/xue-wyg.zip')
def early(k,v,p,stop=None):
 r=E[k][(v,p)].copy();t=r['source_paragraph'];r['span_start']=0;r['span_end_exclusive']=t.index(stop) if stop else len(t);r['full_narrative']=t[:r['span_end_exclusive']];return r
def wyg(v,a,b):
 f=next(f for f in Z.namelist() if f.endswith(f'_{v:03d}.txt'));raw=Z.read(f);l=raw.decode().splitlines()
 def leaf(n):return next((x for x in l[:n][::-1] if x.startswith('<pb:')),None)
 return dict(repository='kanripo/KR3e0070',ref='051f31b57f1d75235813ede19ab715293d124598',file=f'KR3e0070_{v:03d}.txt',sha256=hashlib.sha256(raw).hexdigest(),lines=[a,b],leaf_start=leaf(a),leaf_end=leaf(b),raw_lines='\n'.join(l[a-1:b]),source_url=f'https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{v:03d}.txt#L{a}-L{b}',status='fixed_electronic_original_not_separately_image_collated')
R=[]
def row(i,starts,roles,images,notes,earlies):
 p=P[i];t=p['source_paragraph'];starts=[t.index(a) for a in starts];starts.append(len(t));spans=[]
 for j,(a,b,role) in enumerate(zip(starts,starts[1:],roles)):spans.append(dict(id=p['id']+'-S'+str(j+1),start=a,end_exclusive=b,role=role,source_text=t[a:b]))
 R.append(dict(source_id=p['id'],source=p,late_original_archive='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b09-jingyue-20261222-v1',late_image=images,spans=spans,early_source=earlies,review=notes,net_new_case_count=None))
row(17,['張宜人','（薛按）'],['patient','editor_attribution'],{'asset':'CADAL06055409.djvu','physical_pages':[116,117],'locator':'116第4欄圓圈後起至117第1欄不救，署薛按'},'張宜人自用草藥後不救；早《外科心法》同段後續通論及智化寺僧另一患者，不能併入張氏。',[early('xf','卷四',18,'嘗見老弱者')])
e=early('xf','卷五',1,'周國用');e['direct_early_image']={'asset':'WKXF-2.pdf','physical_pages':[1,2],'source_release':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a02-20261215-v1','sha256':'0f786f6e868c9dccece7203ab5b1cc1a2296aebc6ce63fe0181bff755e7dcd6d','locator':'嘉靖卷三第1頁左至第2頁右；右半前四欄至果殁火旺之月'}
row(74,['陸司廳子'],['patient'],{'asset':'CADAL06055410.djvu','physical_pages':[70,71],'locator':'70左末起陸司廳子，71右四欄至膿盡脈澀而愈，圓圈另起男子'},'重要：嘉靖原圖署陸司廳子仁，早本病程初愈、至冬脈復數、最終果殁火旺之月；晚本只節至初愈。保留完整早案，不可將晚本簡寫的初愈作最終轉歸。周國用、錦衣李大器各另起。',[e])
row(92,['一婦人'],['patient'],{'asset':'CADAL06055410.djvu','physical_pages':[91,92],'locator':'91第3欄圓圈後至第6欄安；92腸癰篇末薛按'},'晚本標薛按，但更早《外科理例》卷七65平行且缺明署；晚本三錢、早本一服須並存，僅文本關聯，不把汪氏引述自動定薛氏親診。',[early('ll','卷七',65)])
row(133,['春元凌待之','秀才王文遠','又胡判官','可見此證'],['patient','patient','patient','general'],{'asset':'CADAL06055410.djvu','physical_pages':[142,143],'locator':'142最末欄凌待之，143右1欄中秀才王文遠、3欄又胡判官、5欄可見此證轉總論'},'三人尾端及各病程明分。早《心法》卷五65、67、66分列完整病例；凌為湖州舉人、王稱京臺、胡再發後不救。不能沿用上一患者轉歸或把三人單列為一案。',[early('xf','卷五',65),early('xf','卷五',67),early('xf','卷五',66)])
row(139,['一儒者'],['patient'],{'asset':'CADAL06055410.djvu','physical_pages':[155],'locator':'第2欄下端一儒起至第7欄而愈，圓圈另起一人'},'四庫《外科樞要》卷二39a細記左尺洪數、左關弦數、右關浮緩按之微弦等，晚書概寫浮弦兩尺浮數。不可將簡化脈象覆蓋早本。',[wyg(14,692,698)])
row(163,['一男子'],['patient'],{'asset':'CADAL06055410.djvu','physical_pages':[182,185,186],'locator':'182足跟瘡立齋曰；185第1欄圓圈後男子至第3欄而愈；186接篇末（俱薛按）實見'},'早《外科樞要》同患者以亦患此承接，晚本補足足跟瘡腫痛。早山茱山藥、晚山藥山茱萸；兩月餘而愈。186原圖實見俱薛按，與182起組、185案文本身相互印證。',[wyg(15,504,506)])
row(199,['一小兒遍身','嘗治小兒丹毒','（俱薛按）'],['patient','generalized_experience_not_independent_patient','editor_attribution'],{'asset':'CADAL06055410.djvu','physical_pages':[231,232],'locator':'231左末小兒遍身皆赤，232右接愈、圓圈嘗治…、俱薛按'},'保嬰早本一小兒有確定平行，嘗治小兒丹毒便秘是概說，不另算一名患者；另《明醫雜著》卷五13b同案後有不同不從砭治而死患者，保持各自轉歸。',[wyg(64,108,108),wyg(5,233,234)])
row(206,['府庠朱宏仁','府庠沈嫗文','一男子，小腹中','一婦人，左手背','（俱薛按）'],['patient','patient','patient','patient','editor_attribution'],{'asset':'CADAL06055410.djvu','physical_pages':[242,243,244,245],'locator':'242朱、沈，243承沈及小腹男子，244承男子及左手婦人，245右首末尾俱薛按'},'晚本合四患者，原圖圓圈明分；早《外科樞要》4案分段，兩處中間另有其它病例並非後書四人病程。婦人各患漸愈、經如期、地黃丸三料痊。沈文中的自幼齧指甲及後兩鬢白點為同人。',[wyg(15,705,707),wyg(15,708,715),wyg(15,720,725),wyg(15,742,749)])
for r in R:
 if r['source_id'].endswith('-133'):
  for e,loc in zip(r['early_source'],['24右半舉人凌待之起至十餘劑而消','24左半京臺王文遠至旬日而斂','24右半胡判官起，跨左半至竟致不救']):
   e['direct_early_image']={'asset':'WKXF-2.pdf','physical_pages':[24],'source_release':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-a02-20261215-v1','sha256':'0f786f6e868c9dccece7203ab5b1cc1a2296aebc6ce63fe0181bff755e7dcd6d','locator':loc}
 for s in r['spans']:assert r['source']['source_paragraph'][s['start']:s['end_exclusive']]==s['source_text']
# fixed late source records preserve, exact early file bytes and original positions.
(D/'SOURCE_AND_SPANS.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in R))
print(len(R),sum(len(r['spans']) for r in R),sum(s['role']=='patient' for r in R for s in r['spans']),sum(len(r['early_source']) for r in R))
