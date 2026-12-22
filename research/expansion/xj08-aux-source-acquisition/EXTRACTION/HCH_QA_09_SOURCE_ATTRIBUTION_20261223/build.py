import json
from pathlib import Path
rows={r["source_record_id"]:r for r in map(json.loads,open("myla-extra/HCH.jsonl"))}
early="https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_001.txt"
spec={
"B12-02":([],["158L第5欄冬官朱省庵起至159R第5欄痊止；隨後大凡停食之症為泛論。"],early+"#L624-L631","早源明薛巳撰相同案，非後評自診。"),
"B12-12":([],["164R第3欄先生治瘧為概述，第6欄起予見時師，予少時曾患此為評者自述。164L末病後調理之法止；不把先生一般治法當作親診。"],None,"評者自敘與薛氏法論，非薛親診。"),
"B12-14":([],["171R第6欄李北泉不嗽起至171L第5欄六味丸矣止。前段李北泉是對B12-13的評論；予往時曾咳嗽多痰為評者自己另一患者經歷；此先服六君子返回李北泉案解釋。"],early+"#L687-L692","早源李北泉案在四庫薛氏醫案，後評自述不得歸薛；兩聲部分離。"),
"B12-15":([("肺脾腎虛也","肺腎虛也","172R第3欄，肺腎二字中無脾；早源L697一致。")],["171L第6欄起，172R第6欄全愈止。後因勞怒仍作為同一人。"],early+"#L693-L699","早源明薛巳撰相同案，脾胃與肺腎兩項診語分別。"),
"B12-16":([("變症矣","變痙矣","172L第2欄高解析局部見疒巠（痙）；四庫電子作痓，並非泛稱變症。")],["172R第7欄地官李北川起，172L第3欄四劑而痊是患者轉歸，隨後感冒咳嗽若誤行發汗過多為泛論。"],early+"#L701-L706","早源明薛巳撰相同案；誤汗所致病名保留見證讀法。"),
"B12-23":([],["175L第3欄武選汪用之起，176R第3欄而痊止；隨後兩欄此乃悞藥而成肺癰為評者評論，獨立補錄。"],early+"#L728-L734","早源相同個案，HCH相鄰評語評論先生治肺癰法，不可作另一患者。"),
"B13-07":([],["179R首欄周上舍起至第5欄不再發止，下一欄一男子神勞另起。"],None,"原段余曰未另題醫者，僅憑聯排不新增薛親診認定。"),
"B13-08":([],["179R第6欄一男子神勞起至179L第2欄歿止，後太守錢東圩另起。始服後改方、死亡同一人。"],None,"原段余曰未另題醫者；不併前後患者。"),
"B13-09":([("繼一勞傷","繼又勞傷","180R第4欄原字又，非一。")],["179L第3欄太守錢東圩起至180R第5欄不起止；肩疽先愈、後喘嗽及又勞傷亡陽為同一患者。字號圩按原見，未作外部人名歸一。"],None,"原段余曰未另題醫者；不把原述警告視作後期病因已證。")
}
out=[]
for key,(chg,bound,link,role) in spec.items():
 k="HCH-S2-"+key;r=rows[k];old=r["passage"];new=old
 for a,b,why in chg:
  assert new.count(a)==1,(key,a)
  new=new.replace(a,b)
 out.append({"source_record_id":k,"frozen_source_record":r["frozen_source_record"],"source_pdf":r["source_image_or_pdf"][0].split("#")[0],"location":r["location"],"old_passage":old,"revised_full_passage":new,"corrections":[{"old":a,"new":b,"evidence":why} for a,b,why in chg],"change_status":"material_correction" if chg else "image_boundary_and_attribution_confirmed","attribution":role,"source_early_parallel":link,"boundary_notes":bound,"not_new_case":True})
p=Path("follow-b11/hchqa09")
(p/"FULL_PASSAGES.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out))
print(len(out),sum(len(x["revised_full_passage"]) for x in out))
