import json, hashlib, zipfile, re
from pathlib import Path
from lxml import html
from urllib.parse import quote
root=Path(__file__).parent
sha=lambda x:hashlib.sha256(x).hexdigest()
z=zipfile.ZipFile('follow-b04/xue-wyg.zip')
def early(v,a,b,start=None,end=None):
 n=next(x for x in z.namelist() if x.endswith(f'_{v:03}.txt'));raw=z.read(n); lines=raw.decode().splitlines()
 full='\n'.join(lines[a-1:b]); t=full
 if start:t=t[t.index(start):]
 if end:t=t[:t.index(end)]
 return dict(vol=v,start_line=a,end_line=b,source_sha256=sha(raw),raw_window=full,case_span=t,source_url=f'https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{v:03}.txt#L{a}-L{b}',status='fixed electronic witness; not image-checked in this batch')
def late(name,ln,start,end,earlies,note,kind='individual_patient'):
 raw=(root/(name+'.html')).read_bytes();h=html.fromstring(raw);e=next(e for e in h.xpath('//*[@data-sec="p"]') if e.sourceline==ln); p=e.text_content(); i=p.index(start);j=p.index(end,i)+len(end)
 return dict(book=name,source_url='https://jicheng.tw/tcm/book/'+quote(name)+'/index.html',source_sha256=sha(raw),html_physical_line=ln,paragraph_sha256=sha(p.encode()),char_span=[i,j],text=p[i:j],kind=kind,early_sources=earlies,note=note,license='Jicheng public-domain editorial CC0, see https://jicheng.tw/tcm/copyright.html',status='electronic source exact span; image not checked')
records=[
late('醫碥',233,'按薛立齋治一老人','治之而愈。',[early(1,378,386)],'與內科摘要顧大有父79歲的具體病情及病程高度對應；晚本省名、年齡、房勞和服藥後次序，增加兩足心如烙。晚本愚謂之後為評者論說，不併入原案。'),
late('醫碥',340,'有婦人先胸脅脹痛','佐以逍遙散而愈。',[early(23,238,252,'靳閣老夫人','○大'),early(27,73,87)],'明醫雜著/婦人良方均為靳閣老夫人；食難進/頗進異讀，晚本省去末次遇怒或睡中抽搐的復發，不可視作持久治癒。'),
late('醫碥',340,'又有人，素無疾苦','白薇湯、倉公散。',[],'與前段婦人分開，作者以此二證辨證；無具體人物，無明署薛氏、實際治療或轉歸，不入親診。','illustrative_unattributed'),
late('雜病源流犀燭',4568,'《濟陰綱目》曰：一婦人經閉八月','二劑漸愈。',[early(38,105,113)],'早本末尾有再用十全大補五十餘劑而安，晚本省略；晚本經濟陰綱目轉引，不另立薛案。'),
late('雜病源流犀燭',6832,'曾有一人跌墜','故以辛溫散之也。',[early(11,411,415),early(69,59,62)],'正體類要寫男子孟秋墜梯，保嬰撮要寫小兒墜樓；處置高度平行但患者年齡及事故差異不能強行合併。晚本新增紅花、再服而愈的說法，兩早本各二錢，應保留來源差異。')
]
with (root/'delivery'/'LATER_WITNESS_SPANS.jsonl').open('w') as f:
 for x in records:f.write(json.dumps(x,ensure_ascii=False)+'\n')
stats=[]
for p in sorted(root.glob('*.html')):
 if p.stem.startswith('wul-') or p.stem=='沈氏女科輯要':continue
 r=p.read_bytes();h=html.fromstring(r);ps=h.xpath('//*[@data-sec="p"]')
 hits=[x.sourceline for x in ps if re.search('薛[氏己已巳]|立[齋斎]|新甫',x.text_content())]
 stats.append(dict(title=p.stem,sha256=sha(r),paragraphs=len(ps),name_hit_paragraphs=len(hits),status='keyword screening only; no exhaustive patient review' if ps else 'directory/stub, not fulltext',url='https://jicheng.tw/tcm/book/'+quote(p.stem)+'/index.html'))
(root/'delivery'/'SCREENING_SCOPE.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
