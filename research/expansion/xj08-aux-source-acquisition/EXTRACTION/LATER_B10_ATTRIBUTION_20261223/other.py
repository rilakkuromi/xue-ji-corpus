from pathlib import Path
import json,hashlib
D=Path('follow-b10'); O=D/'deliver'
S={int(x['id'].split('-')[-1]):x for x in map(json.loads,open('follow-b09/late/selected.jsonl'))}
R=[]
def make(i,spans,original_asset,observation,edits=[],extra=None):
 x=S[i];t=x['source_paragraph'];y={'base_id':x['id'],'book':x['book'],'volume':x['volume'],'html_line':x['html_line'],'source_url':x['source_url'],'source_sha256':x['html_sha256'],'source_paragraph':t,'original_image':original_asset,'observations':observation,'source_spans':[],'variants':edits}
 if extra:y.update(extra)
 for k,(a,b,role) in enumerate(spans,1):
  p=t.index(a) if a else 0;q=t.index(b,p+len(a)) if b else len(t)
  y['source_spans'].append({'id':f'XJ08-AUX-LATE-B10-X{i}-{k:02}','source_offset_start':p,'source_offset_end_exclusive':q,'source_text':t[p:q],'role':role})
 R.append(y)
make(217,[('薛立齋先生曰','又一人病寒疝','非薛氏診治；早見張從正書，存版本誤署證據'),('又一人病寒疝','','明署薛己且早本已確認，既有病例異本引文')],[
{'asset':'UTokyo-B1-33-v3-p43.jpg','location':'左半葉末三欄','holding':'東京大学駒場図書館 B1:33 1645序/資料3002922809','canvas':'https://iiif.dl.itc.u-tokyo.ac.jp/repo/iiif/ff07b206-4084-30c8-47c6-90c80ce77e29/canvas/p43'},
{'asset':'UTokyo-B1-33-v3-p44.jpg','location':'右半葉第1欄「數服而平」','holding':'東京大学駒場図書館 B1:33','canvas':'https://iiif.dl.itc.u-tokyo.ac.jp/repo/iiif/ff07b206-4084-30c8-47c6-90c80ce77e29/canvas/p44'},
{'asset':'CADAL06048796.djvu','location':'132第7–8大欄雙行小字、133第1大欄上部','release':'https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-b07-bencao-zhegong-20261222-v1'},
{'asset':'CADAL06048749.djvu','location':'122第6–7大欄','catalog':'https://commons.wikimedia.org/wiki/File:CADAL06048749_%E5%84%92%E9%96%80%E4%BA%8B%E8%A6%AA%C2%B7%E5%8D%B7%E4%B8%80~%E5%8D%B7%E4%BA%8C.djvu'}],
'倪朱謨本實將兩案連在薛立齋先生曰之後，非電子標點錯置；眼案原文一醫教服，歷史引述非親診，且更早《儒門事親》敘事實證不屬薛己。《本草綱目》將寒疝署太醫薛己，眼案另署張子和，藥物由張本苦苣到李本苦豆/胡盧巴、倪本胡盧巴，敘事後世改寫。寒疝回接B07-018及嘉靖外科心法；不另立案。',extra={'earlier_witnesses':[
{'book':'儒門事親','volume':'卷二','asset':'CADAL06048749.djvu','physical_page':122,'transcribed_from_image':'又有病目不觀者思食苦苣頓頓不闕醫者以為有蟲曾不周歲兩目微痛如蟲行大眥漸明俄然大見','reading_note':'不觀／不覩版本異讀保留，圖前字形觀；苦苣確非胡盧巴。'},
{'book':'本草綱目','volume':'卷十五胡盧巴','asset':'CADAL06048796.djvu','physical_page':'132–133','transcribed_from_image':'太醫薛己云一人病寒疝陰囊腫痛服五苓諸藥不效與此而平也又張子和儒門事親云有人病目不觀思食苦豆即胡盧巴頻頻不缺不周歲而目中微〔痛字漫漶〕如蟲行入眥漸明而愈','source_link':'https://github.com/rilakkuromi/xue-ji-corpus/blob/456198d778e4b27b4ddd5a1870a526b238ab7934/research/expansion/xj08-aux-source-acquisition/EXTRACTION/LATER_CASES_20261222_B07/README.md','prior_record':'AUX-LATER-B07-018'}]})
make(219,[('立齋曰','又有久患崩者','薛氏晚出引案1'),('又有久患崩者','崩且水瀉','薛氏晚出引案2'),('崩且水瀉','','病機方論，非明確第三患者')],[{'asset':'CADAL02032781.djvu','location':'51第7欄–52末；51是實物物理頁，非印刷葉','catalog':'https://commons.wikimedia.org/wiki/File:CADAL02032781_%E9%A6%AE%E6%B0%8F%E9%8C%A6%E5%9B%8A%E7%A7%98%E9%8C%84%E9%9B%9C%E7%97%87%E5%A4%A7%E5%B0%8F%E5%90%88%E5%8F%83%EF%BC%88%E5%8D%81%E4%B9%9D%EF%BC%89.djvu'}],
'兩患者、後續為一般性病機。印本有立齋曰，不能因後人署名即斷定早本獨立新增。此刻首例「凡無根之火」，電子此；另一印本作此，保留異讀。',edits=[{'source':'此無根之火','scan':'凡無根之火','location':'51c9'}])
make(220,[('立齋曰','一婦經閉','理論'),('一婦經閉','','薛氏晚出引案')],[{'asset':'CADAL02032782.djvu','location':'107第8–9欄至108第1–5欄','catalog':'https://commons.wikimedia.org/wiki/File:CADAL02032782_%E9%A6%AE%E6%B0%8F%E9%8C%A6%E5%9B%8A%E7%A7%98%E9%8C%84%E9%9B%9C%E7%97%87%E5%A4%A7%E5%B0%8F%E5%90%88%E5%8F%83%EF%BC%88%E4%BA%8C%E5%8D%81%EF%BC%89.djvu'}],
'原圖107末立齋曰，前面黃衣神女是滑伯仁醫驗明署，不併入薛氏。108「一婦經閉八月」為獨立病案，末愈。女科經綸亦見相同署名，已有來源關聯，不自動新增案。',extra={'parallel_source':'https://jicheng.tw/tcm/book/%E5%A5%B3%E7%A7%91%E7%B6%93%E7%B6%B8/index.html'})
(O/'BENCAO_FENG_ATTRIBUTION.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in R))
print(len(R),sum(len(x['source_spans']) for x in R),sum(len(x['source_paragraph']) for x in R))
