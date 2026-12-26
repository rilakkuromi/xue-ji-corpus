import json,glob,hashlib
from pathlib import Path
from lxml import html
root=Path(__file__).resolve().parents[1]; d=Path('/workspace/shared/xj08-gong-b02')
sources={}
for m in json.loads((root/'SOURCE_COMPARISONS.json').read_text()):
 f=d/m['file'];assert hashlib.sha256(f.read_bytes()).hexdigest()==m['sha256']
 t=html.parse(str(f));sources[m['title']]=(m,{e.sourceline:e.text_content().strip() for e in t.xpath('//main/*[@data-sec="p"]')})
assert hashlib.sha256((d/'nk-06248.pdf').read_bytes()).hexdigest()=='31242d851036ad788b187f52f606dcc130b83606da845232fd91549b4f54106c'
assert hashlib.sha256((root/'Tianyige-0004764.pdf').read_bytes()).hexdigest()=='0bf78d82e6ebc0625f2205040c41c369006ea1378922ff53accfc373b8988083'
nk='內科摘要'
# 人工実圖判讀，後本/早本不同實物不可互改；電子原文完整保留。
notes={
3:( [(nk,158),('校註婦人良方',2361)],'30L–31L','235R–L','晚抄「陸陳湖母」及「迎余折中」等簡化；早刻明見「伷云家母」、朱存默氏建議、乃請立齋先生折中、末署陳湖眷生陸伷。患者為陸伷母；早期家屬署信，不是薛氏第一人稱自述。良方另一平行段仍保留。'),
5:([(nk,172)],'35R（前崔司空34L–35R）','235L–236R','早刻羅給事「此脾腎氣虛而下陷也」，晚抄「此脾胃氣虛而下陷也」。崔司空是前一患者，早電子同段不得合併。末肢體腫脹而死者為泛述，羅給事兩劑愈，不混為其結局。'),
10:([(nk,186),(nk,187),(nk,188)],'37L–39R','236L–237R','早刻38R有木香（吳茱、炮薑、木香、肉桂），晚抄236L方中無木香；兩本後附泛論不得當作患者實施。晚電子「肺胃」原抄237R明為「脾胃」。早刻後論有較長刪節。'),
12:([(nk,118),('明醫雜著',159)],'18R–L','237R–L','兩圖患者均「徐道夫母」，晚電子誤徐道大；早刻「俟滾先服煎熟再進」，晚抄省去。早刻第二句「向使泥其痛無補法」以下在同頁，明醫電子省略。'),
14:([(nk,309),(nk,310)],'63L–64R','237L–238R','算法最高匹配是後附東垣通論而非病例；早刻「茯神」而晚抄「茯苓」，後段復勞役為同人。原書兩段連續，東垣論不得當薛氏親自施治。'),
18:([(nk,203),(nk,204)],'42R','238L','早刻與晚抄均「每勞咳嗽」「自用參蘇飲」，晚電子「每患咳嗽」「用參蘇飲」漏自用。誤用前藥引發項強等，不能標記初始症狀/薛氏處方。末感冒咳嗽為條件通論。'),
19:([(nk,208),(nk,209)],'42L–43R','238L–239R','早刻和晚抄均「胸腹作脹」，晚電子「心腹」誤；此在自用牛黃清心丸後出現，非起始咳嗽伴症。後附「經云」分層。'),
29:([(nk,363)],'74R–L','240L','早刻有辛丑夏嘉興屠內翰第、張東谷之名、翌早請見、後率其子以師余。晚抄略去場景與拜師；其子未載診治，不是第二患者。晚抄名末字筆形似如，電子谷，暫存疑。'),
43:([(nk,169)],'34R–L','243L','早刻「乃求治于立齋先生先生曰爾病脾腎兩虛內真寒而外虛熱」末署長洲朱紹，諸疾遄已及三年前經過；晚抄改第一人稱余曰、脾肺兩虛（圖實見）、外假熱，只保至血止。診治歸薛、敘事者朱紹本人，不能以晚抄作薛氏自述或替代全案。'),
45:([(nk,133),('女科撮要',86),('校註婦人良方',1691)],'21L–22R（至「諸症悉愈」）','244R',' 早刻「一婦人」案至兩月餘諸症悉愈，緊接下一個佐云是朱佐自述。晚抄也清楚另起朱介庵；晚電子女性作一婦女，晚抄一婦人。女科和良方有不信及月經不止等病程，不可把省略解作不存在；不能把朱佐當女性患者。'),
46:([(nk,133)],'22R–L（自「佐云」至「朱佐頓首拜書」）','244R','早刻署「杉墩介庵朱佐頓首拜書」、甲辰十二月望後二日。內科電子把此與上一婦合段，實為另一男子第一人稱署信；晚抄改「朱介庵」「余曰」，左右症狀原抄清楚左足，電子手足錯。早刻甲辰歲求治於立齋先生及己亥夏月，晚抄略時間。'),
55:([(nk,69)],'5R–L','246R','關鍵結局：早刻蔣大用初愈，後惑乾坤生意方朝餌暮服搜風天麻二丸，「以致大便不禁飲食不進而歿」。晚抄直接止于而愈，下一男子另起。不能把初次改善當最終轉歸；後自行服藥非薛處方。'),
56:([(nk,70)],'5L–6R','246R','早刻與晚抄均「一男子卒中口眼喎斜」；電子「一男卒中喎斜」省字。晚抄亦有條件性舌喑足痿；不要作實際症狀。早刻末輕者自蘇重者或死是通論，不是此患者死亡。'),
58:([(nk,72)],'6R–L','246L','早刻「吾師僉憲高如齋自大同回」，晚抄明見「僉憲高如齋自大同歸」；師生身份、先生自言未服風劑等省略。晚抄仍一獨立患者，非前一體肥善飲男子。'),
62:([(nk,96),(nk,97),(nk,98)],'12R–13R','247R–L','兩實物均「夫陰虛乃脾虛也」非晚電子肺虛；「又用八珍湯調補而愈」早刻，晚抄「調補而愈」可對。前段為徐克明多次自用藥惡化後再診，後段是病機論，不另立患者。'),
64:([(nk,103),(nk,104)],'14L–15R','248R','早刻「癸卯春人日…有儒者許梅村云舍親馬生者…許往詢之果然」，晚抄只作「馬生者…詢之果然」；薛介入治療證據明確但面診未證，許是代詢者非第二患者。「純補元氣」兩圖，晚電子多上字；早電子余親與早刻舍親異。')
}
rows=[]
for f in sorted(root.glob('B01_case*.jsonl')):
 for x in map(json.loads,f.open()):
  if x['early_text_candidates'][0]['score']>=.85:continue
  n=int(x['record_id'].split('-')[-1]); refs,early_img,late_img,note=notes[n]
  full=[]
  for w,l in refs:
   m,ss=sources[w]
   full.append(dict(work=w,html_line=l,source_file=m['file'],source_sha256=m['sha256'],text=ss[l],physical_locator=early_img if w==nk else None,source_status='早期著作電子原段+NCL刻本定向實圖' if w==nk else '平行電子段，未新增回圖'))
  rows.append(dict(overlay_id=f'MH-B03-{n:02}',original_source_id=x['record_id'],late_electronic_text=x['source_text'],late_html_line=x['html_line'],late_pdf_locator=late_img,algorithm_score=x['early_text_candidates'][0]['score'],early_full_source_paragraphs=full,findings=note,scope='完整電子原段保留，實圖只就列明案界/差文核對，非逐字終校；不作全庫去重或新獨立案'))
assert len(rows)==16
out=root/'B03'/'LOW_SCORE_OVERLAYS.jsonl'
out.write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in rows))
print(len(rows),len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
