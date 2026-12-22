import json
from pathlib import Path
rows={r["source_record_id"]:r for r in map(json.loads,open("myla-extra/HCH.jsonl"))}
links={r["source_record_id"]:r for r in map(json.loads,open("follow-b11/source_map/CANDIDATE_LINKS.jsonl"))}
spec={
"B07-05":([], "41R–L重按則軟濡，早本作澀；前段王竹西治、後段余治，兩個診療主體不合併。"),
"B10-07":([("十一日吐苦水","十一日吐苦〔心？〕","111R第2欄原字形似心，非明確水；保留疑字不擅定。")], "110L–111R涼水原印保留。111R–L評者稱先生為子，余母為前層敘事者之母，附評另列；早本卷一相應敘事。"),
"B15-03":([("而行不便，天日衆","而行，不便天日，衆","226L–227R原印不便天日連文，早本辨字；只調標點，不改印字。")], "早本對應作辨；暫保留原版便。"),
"B15-25":([], "238L–239R楊朴菴原印與早本村不同。末若汗多以下為泛論非個案結局，保留而分層。"),
"B16-18":([], "264R累婚原印如此，早本畢婚；不強制統一。"),
"B14-20":([], "210R–L五苓瞿麥、飲食不甘皆原印，早本差異不套入。"),
"B11-18":([], "150R大黃減半原印，早本或半；結尾此等元氣百無一二是泛評。"),
"B11-16":([("而足脹腫","兩足脹腫","149L原印兩足，早本相同。")], "同一患者誤治至治癒。"),
"B10-10":([], "115L–116R五苓散原印，早本五芩；尋讀相鄰秀才楊君爵另案。"),
"B10-19":([], "122R–L但如此稟厚不多耳原印。前段移門評語屬B10-18非錢可久。"),
"B09-06":([("因醉臥","因醉睡","86R第3欄睡。"),("熟摩","熱摩","86R第4欄熱。"),("每加劇","每每加劇","86R第4欄尾至第5欄首連印兩個每。"),("喟嘆曰","喟然嘆曰","86R第7欄然字。"),("虛使之然","虛寒使之然","86R最左欄寒字。"),("若專主脾，則誤矣","若專主脾胃，誤矣","86R末至86L首胃跨欄。"),("嘉靖甲辰年二月","嘉靖甲辰十二月","86L第5欄十二月。")], "患者朱佐自署、立齋先生施治。86R腹間重疊字形待更高解析度確認，舊漉漉保留疑讀；蓋八味未印丸。日期甲辰十二月望後二日，不是二月。"),
"B09-07":([], "86L–87R脾胃虛寒原印與早本脾土異，保留；前段朱佐簽署已結案。"),
"B09-08":([("腹惡寒，外惡熱","腹惡寒而外惡熱","87R原印而。"),("必煎食","必兼食","87R原印兼。")], "四物玄參之類而歿；保持否定及結局。"),
"B16-13":([("又服清濕","又服導濕","261L–262R原印導。"),("瘡突小如桃","瘡突出如桃","262R原印出。")], "乃服前藥與早本仍不同，原印保留，半載得痊。"),
"B16-15":([("口乾面黯","口乾面黧","262L面黧原印；前半色黯不改。")], "保留兩處不同字。"),
"B08-14":([], "73L–74R李杜川原印，與早本李北川不同；不憑他本更名。"),
"B13-17":([("精神素怒","精神善怒","191R末欄善怒。"),("熱從臍起","熱從腹起","191L首欄腹。")], "191L而愈止；若人少有老態以下另一般醫論。"),
"B09-14":([], "98L冰水、尺脈洪大而數、王太僕曰、不月而愈均見圖；診療敘事中引王太僕醫論，不把王太僕判成當面診者。"),
"B08-23":([], "79L–80R完整連續患者敘事，諸病益甚跨頁。80R尋愈止，下接一男子每勞肢體時痛另案。"),
"B11-27":([], "153L一老人至不數服而瘥完整；此四條皆似痢非痢為其後泛評，非第二患者。"),
"B13-14":([], "188L表弟婦至而愈，後小字詳見婦人血崩屬原交叉索引，下接一婦人不得於姑另案。")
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
p=Path("follow-b11/qa11");(p/"FULL_PASSAGES.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out))
print(len(out),sum(len(x["revised_full_passage"]) for x in out),sum(len(x["corrections"]) for x in out))
