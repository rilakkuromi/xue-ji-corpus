import json
from pathlib import Path
rows={r["source_record_id"]:r for r in map(json.loads,open("myla-extra/HCH.jsonl"))}
links={r["source_record_id"]:r for r in map(json.loads,open("follow-b11/source_map/CANDIDATE_LINKS.jsonl"))}
spec={
"B09-01":([("後復以參术","後投以參术","82R第1–2欄投非復。"),("〔鑑？〕潭","鑊潭","82R第5欄3000px局部明見金旁蒦。")],"沈大雅署名，自述其母病程，立齋先生診治。81R等物、以胃經、81L其涎原印，早本另讀不取代；卷上終在82R，82L另卷起。"),
"B09-04":([], "85R食之反出原印之，早本入；本見證完整案首也有盛暑喜燃火等句。"),
"B09-09":([], "87L陳禪林與早本陳禪亭有別；辭不治止，後經云一般醫論非結局。"),
"B09-08":([("腹惡寒，外惡熱","腹惡寒而外惡熱","87R原印而。")],"QA11必兼食實為誤判，87R放大至3000px局部清晰見煎（下四點），恢復凍結必煎食，早本異文不得代替。此條優先於QA11。"),
"B10-15":([], "119R–L左關弦長原印，早本增緊右關弦；勿以他本補入。治之而愈為案尾，若食已消以下泛論。"),
"B13-26":([], "194L–195R倩合餽送原印，早本修合；末脾胃虛者無不受害係泛指，非新增若干病人。"),
"B13-27":([],"先兄敘事原印清楚，切勿自動歸為薛己親診；此當與火不歸源條參看是原附註。"),
"B05-18":([], "217R十全大補湯、補中益氣湯加炮薑至全愈均見圖；和B14-28同一源位置，早本定位窗口尾截短非缺字證據。"),
"B14-28":([], "同B05-18，217R第一至四欄，一患者。"),
"B05-19":([("是禮遇益厚","〔錄？〕是禮遇益厚","217L第3欄末一字似錄，保留疑。")],"李蒲汀南少宰時起病與辛卯得子同一患者；醫方猶公案也見圖，早本異文不改。與B14-29同位。"),
"B14-29":([("錄是禮遇益厚","〔錄？〕是禮遇益厚","217L第3欄末一字疑錄，未確。")],"與B05-19同位置。早本對齊覆蓋不足，不據推測改前段。"),
"B15-10":([("黎仲之","黎仰之","229R第6欄仰，與早本同。"),("而痊","而瘥","229R最左欄瘥。")],"山梔茯神陳皮原印完整，勿依他本刪茯神；而瘥字形原圖可辨。"),
"B15-11":([], "230R尚寶劉穀齋清楚，早本截斷首稱但不可刪除。"),
"B15-14":([], "230L柴胡當歸清晰，與早本白術當歸不同，保留。"),
"B15-35":([], "241R顧同屋來原印暫保留，早本顧同厓求；不可先行合名。下接賀立庵轉述另案。"),
"B15-32":([("予膠友","予憶友","241R第7欄憶非膠。")],"賀立庵轉述伯父賀岳治孕婦，非敘者親診；其後241L予常記以下敘者內人是另一患者B15-33，不併案。"),
"B17-T04":([("茱萸芩歸","茱萸芎歸","273L首欄芎，與早本相應；原印前有龍膽草。")],"張檢齋一案至而愈止，下接一男子莖中痛另案。"),
"B05-21":([("楊啟元素勤苦","楊啟元，素勤苦","278L第2欄連文，姓名啟元，素為副詞。"),("吐血發瘧","吐血發痙","278L第2欄痙，非瘧。"),("而瘧愈","而痙愈","278L第4欄痙。")],"B17-T17同一源段，兩ID不可分成兩患者。"),
"B17-T17":([("楊啟元素勤苦","楊啟元，素勤苦","278L第2欄斷句。")],"痙原印正確，與B05-21同位。"),
"B05-22":([("翕然，雖","翕然而隨，雖","279R第3欄而隨漏錄。")],"十四歲童子病程內引用丹溪先生和精血篇，兩段泛論不是另兩個患者；末及地黃而瘥原印。與B17-T18同位。"),
"B17-T18":([("而痊","而瘥","279R第6欄末瘥。")],"B05-22同源段；翕然而隨原印正確，地黃未印丸。"),
"B17-T23":([("飲食勞後及懷怒","飲食勞役及惱怒","285R第2欄3000px局部勞役、惱怒俱清楚。")],"保留首鬚眉髮，舊末鬚髮字形尚待辨，早本眉髮供查；下接一男子年二十另案及史萬湖他述。"),
"B05-28":([("難治。後果然","辭不治。後果然","290R第3欄明印辭不治。")],"289L–290R黑點原印，早本黯，不能替換；與B17-T32同位。"),
"B17-T32":([], "290R辭不治、後果然原印，原文無明言歿，不推斷轉歸；同B05-28。")
}
out=[]
for key,(chg,note) in spec.items():
 k="HCH-S2-"+key;r=rows[k];old=r["passage"];new=old
 for a,b,why in chg:
  if key=="B09-06" and a=="每加劇" and False:
   assert new.count(a)==2;new=new.replace(a,b)
  else:
   assert new.count(a)==1,(key,a);new=new.replace(a,b)
 out.append({"source_record_id":k,"frozen_source_record":r["frozen_source_record"],"source_pdf":r["source_image_or_pdf"][0].split("#")[0],"location":r["location"],"old_passage":old,"revised_full_passage":new,"corrections":[{"old":a,"new":b,"evidence":why} for a,b,why in chg],"change_status":"material_correction" if chg else "image_variant_or_boundary_confirmed","source_early_parallel":links.get(k,{}).get("source_url"),"attribution":r["speaker_or_clinician_as_recorded"],"boundary_notes":[note],"not_new_case":True})
p=Path("follow-b11/qa12");(p/"FULL_PASSAGES.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out))
print(len(out),sum(len(x["revised_full_passage"]) for x in out),sum(len(x["corrections"]) for x in out))
