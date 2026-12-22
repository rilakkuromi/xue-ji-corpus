import json
from pathlib import Path
rows={r["source_record_id"]:r for r in map(json.loads,open("myla-extra/HCH.jsonl"))}
links={r["source_record_id"]:r for r in map(json.loads,open("follow-b11/source_map/CANDIDATE_LINKS.jsonl"))}
spec={
"B06-13":([], "32R–L韓廷儀自先患風症至三月餘安完整一人。余診療主體未明，無早本定位不可直接新歸薛己。"),
"B06-16":([("餌服風藥","顧反服風藥","34L第3欄顧反。")],"己酉夏應試南都；敘事者是吳公甫的姻親及聯社見聞者，非直接施治者，後見腿足酸疼泛論分離。"),
"B07-18":([], "49L–50R四十五六歲至今十有五年，明言遵先生遺教，是評者自身病程而非先生親診；相鄰男子另案。"),
"B07-26":([], "54R–L同一儒者勞役及勞神三階段，案首一儒者，炮薑肉桂而愈止；後一男子另案。余未明不直接定薛。"),
"B09-03":([], "84L予少年自述枳朮丸後不利，此為編者自述，以至今脾氣不耐饑飽收束；不視作薛氏親診。"),
"B10-08":([], "111L–112R一男子兩脇脹悶至吐膿而歿；非前案余母太宜人，同頁評語在獨立欄，案界明確。余尚無早源定位。"),
"B12-05":([], "161L予表兄沈鴻生孝廉，自閩遊回病至鼓脹亡；敘事者為見聞親屬，未載先生或本人施治，非薛親診；前後泛論不另計患者。"),
"B14-09":([], "198L–199R婦人初病、恚怒復發與祛痰誤治至兩月餘愈連續同人；199R下一標題附論各項痰症係泛論。余未明。"),
"B15-05":([], "227L予六旬矣，自己治目痛，另稱先生推本於脾胃；不能把第一人稱當薛己，末泛論另層。"),
"B15-08":([("每強閱久久閱","每強閱及久閱","228L第4–5欄及，非前一個久。")],"228L–229R弱冠一二年後及後因指麻，為同一評者自述；末非關血少也跨頁，非先生新案。"),
"B15-22":([("予撥聽之","予摠聽之","238R第3欄末3000px局部扌旁悤，摠。")],"此症病因不一至有疑寧勿藥通論，其後予兩類小便及體感是同一人自觀察，明言不治；先生言肺不能生腎是引述，不能作親診。")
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
p=Path("follow-b11/qa13");(p/"FULL_PASSAGES.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out))
print(len(out),sum(len(x["revised_full_passage"]) for x in out),sum(len(x["corrections"]) for x in out))
