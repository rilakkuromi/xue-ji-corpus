# Reproduce electronic source extraction and source-aligned variants from explicit visual checks.
import json,re,hashlib
from pathlib import Path
from html.parser import HTMLParser
# Usage: python build.py 發揮.html ; requires lxml.
import sys
from lxml import html
import re,collections,difflib,json
def get(p):
 t=html.parse(p).xpath('//main/*'); vol=''; head=''; a=[]
 for n,e in enumerate(t,1):
  s=e.text_content().strip()
  if e.tag=='h1':vol=s
  if e.tag=='h2':head=s
  a.append(dict(i=n,vol=vol,head=head,text=s,norm=norm(s),tag=e.tag))
 return a
def norm(s):
 return re.sub(r'[^\u3400-\u9fff]','',s).translate(str.maketrans('裏裡脉症证愈瘳疮痈疽疹脓肿术药归黄芪渴饮汤剂发热疔疗针','里里脈證證愈瘥瘡癰疽疹膿腫朮藥歸黃耆渴飲湯劑發熱疔療針'))
def grams(s,k=3):return set(s[i:i+k] for i in range(len(s)-k+1))

s=get(sys.argv[1])
spec=[
(258,'37L–38R',['XJ-LZWKFH-C-V3-P009-2','XJ-LZWKFH-C-V3-P009-3'],'當歸補血治之','當歸補血湯治之','兩人並愈，末尾共用；前案並非無載結局。原刻明見湯，不改固定底本。','如福泉黃吏部','齊氏云'),
(326,'46R',['XJ-LZWKFH-C-V3-P074-1'],'攻裡之劑','攻毒之劑','先前所服藥類有異，病程分兩階段；不默改電子。','一婦人','凡瘡'),
(338,'48R',['XJ-LZWKFH-C-V3-P086-1'],'腿筋攣','腿腫筋攣','原刻多一腫字，為症狀檢索有意義的差別。','一婦人','腎經虛寒'),
(354,'50R–50L',['XJ-LZWKFH-C-V3-P102-1'],'更以加味敗毒散，四劑而愈','更以獨活寄生湯，四劑而愈','兩個見證記載不同收尾方名；次年復發仍同一婦人，保留兩版；不可將古籍史料作處方建議。','一婦人',None),
(363,'51L',['XJ-LZWKFH-C-V3-P111-1'],'二服頻愈','二服頓愈','治後反應讀法不同。','一男子','河間云')
]
out=[]
for i,page,ids,old,new,note,start,end in spec:
 p=s[i-1]; assert p['i']==i and old in p['text']
 full=p['text']; a=full.index(start); b=full.index(end,a) if end else len(full)
 case=full[a:b].strip()
 assert old in case
 out.append(dict(id=f'WKFH-B05-{i}',source_work='立齋外科發揮',dom_index=i,source_url='https://jicheng.tw/tcm/book/立齋外科發揮/index.html',core_ids=ids,source_paragraph=full,case_start=a,case_end=a+len(case),case_electronic=case,print_source='WUL ヤ09 00584 0031 第一冊',pdf_halfleaf=page,print_observed=new,electronic_reading=old,reading_overlay=case.replace(old,new,1),overlay_note='仅变更明确核对的差异，非全案逐字新转录；标点沿电子见证。',conclusion=note,attribution='薛己著述内记载；不据此自动认定每案亲诊',new_independent_case=False))
Path(__file__).with_name('VARIANT_OVERLAYS.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
