from pathlib import Path
from lxml import html
import json,hashlib
D=Path('follow-b06/delivery')
sources={'fl':'校註婦人良方','nv':'女科撮要','nk':'內科摘要','fy':'立齋外科發揮','xf':'外科心法','ll':'外科理例','my':'明醫雜著','ji':'濟陰綱目'}
spec=[
(1,[('nk',277)],'完整早本明男子及法制清氣化痰丸，晚書服之省人別和方名。'),
(2,[('fl',368),('nv',114)],'早本具名方健甫內／方乾書乾內錢氏及五十歲，辛丑－甲辰多階段，晚只截復發。兩早文聲部不同，方乾書為家屬證言；晚本昏憤、接之異字，須用原本。'),
(5,[('ji',2875)],'具名地官胡成甫之內，妊娠久痢，後本省姓名、診語並作久利及顯。'),
(6,[('fl',5625),('ji',3987)],'兩早本數劑不發，沈本數刻不發疑誤；兩文本仍需回圖才校定。'),
(7,[('fl',5368)],'沈書省略多次誤治、血鱉說、去血及病情轉移，早本明最後愈。'),
(8,[('xf',518),('ll',1664),('ji',3810)],'心法具名汪中翰側室，滑數；理例匿名滑數；濟陰洪數，沈本洪數。心法另有人臍膿不愈，不併產婦。'),
(13,[('fl',2222),('nv',75)],'兩早本俱飲食少思、齒頰似瘡及兩月/又月餘的病程，晚書省略。'),
(14,[('fl',2223),('nv',76)],'兩早本月經不調、小便不利、二年餘，晚書省略，與上一婦分開。'),
(17,[('nk',174)],'早本自用大黃，晚泛稱下藥；一鍾而蘇／一劑而蘇，保存原讀。'),
(19,[('nk',76)],'早本有後續勞役或入房復作、用前藥隨愈，晚本省略。'),
(21,[('fy',430),('ll',1311)],'發揮最後加味敗毒散四劑，理例獨活寄生湯四劑，醫述同後者；理例原圖176L-177R已讀，末方確為獨活寄生湯四劑，不將二方合成同一病程。'),
(22,[('fy',431),('ll',1312)],'發揮及理例附骨癰，醫述附骨疽；理例177R另起一人。'),
(23,[('fy',431),('ll',1313)],'發揮具名俞魯用，理例177R匿名另起一人；醫述與發揮人名相合，但不能因此把汪機書所有匿名當薛親診。發揮同段另有兩個患者與通論。'),
(26,[('fl',492),('my',766)],'早本具名靳閣老夫人，先犀角散四劑後加味逍遙，然後鬱怒復發，醫貫第三方轉述完整主線，但省姓名。')
]
p={}
for k,n in sources.items():
 b=Path(k+'.html').read_bytes();m=html.fromstring(b).xpath('//main')[0]; vol='卷首'
 for e in m:
  if e.get('data-sec')=='h1':vol=e.text_content()
  if e.get('data-sec')=='p':p[k,e.sourceline]=(n,vol,e.text_content(),hashlib.sha256(b).hexdigest(),len(b))
R=[]
for i,ls,note in spec:
 e=[]
 for k,l in ls:
  n,v,s,h,size=p[k,l];e.append(dict(book=n,volume=v,raw=s,html_line=l,sha256=h,bytes=size,source_url=f'https://jicheng.tw/tcm/book/{n}/index.html'))
 rec=dict(late_id=f'AUX-LATER-B06-{i:03}',source_full_blocks=e,judgment=note)
 if i in [21,22,23]:rec.update(image_release='https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-ncl06028-wkll-20261222-v1',image_file='NCL-06028.pdf',physical_pages=[176,177] if i==21 else [177],region='176左末至177右首' if i==21 else '177右半第2／第3欄',image_verified=True)
 R.append(rec)
D.joinpath('FULL_PARALLEL_SOURCES.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in R))
print(len(R),sum(len(x['source_full_blocks']) for x in R))
