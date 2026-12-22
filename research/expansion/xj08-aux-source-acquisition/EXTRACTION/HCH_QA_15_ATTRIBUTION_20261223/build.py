import json
from pathlib import Path
rows={r["source_record_id"]:r for r in map(json.loads,open("myla-extra/HCH.jsonl"))}
links={r["source_record_id"]:r for r in map(json.loads,open("follow-b12/source_map2/CANDIDATE_LINKS.jsonl"))}
spec={
"B05-01":([], "46R同B07-10的同一物理案位，原印時瘡，不能重計。由而愈止。"),
"B05-03":([], "123R同B10-21同一物理案位，至而愈止，後若脾氣鬱滯為條件論述。"),
"B07-06":([], "42L先生嘗自云，指先生自述身體反應及自用方；後又改方書云係引書，不作另外患者。"),
"B07-07":([("勞傷中氣","勞傷中風","43R第2欄3200px原印風，四庫卷1 L81–83作氣；保留黃承昊本異文，不默改為早源。")], "病例至而愈，下一欄補中湯加半夏係編者釋方。"),
"B07-08":([("三月餘而痊","三月餘而瘥","44R第2欄瘥。")], "43L–44R錦衣楊永興至壽踰七旬，後外科精要云為書引，非獨立患者。"),
"B07-09":([], "44L–45R先母七十五，四庫卷1 L90–92同文；此處為薛氏來源所見的親屬案，不能當黃承昊母親。至諸症悉愈，後肝腎陰氣不足為評。"),
"B07-10":([], "46R與B05-01為同位，保留兩凍結ID，不重計。"),
"B07-16":([("而痊","而瘥","48L第五欄瘥。")], "48L產婦因怒復作屬同一患者，後下一產婦另起。"),
"B07-17":([("數劑而痊","數劑而瘥","49R第三欄瘥。")], "48L–49R兩手麻木產婦至而瘥，後鬱火傷脾泛論；不是前產婦。"),
"B07-19":([], "50R男子止於當用…治之，只有建議沒有療效；隨後時師治此症評語。"),
"B07-20":([], "50L婦人止於當用…治之，沒有結果，下一男子另案。"),
"B07-22":([], "51R男子至二丸補之，介入語先生治足三陰虛為編者評；51L婦人後明說俱不從余言，各執…而殞，兩人共用結局，不把建議算已施治。"),
"B07-23":([], "51L婦人與51R男子兩位，原文俱不從余言、各執…而殞明確共用結局；共享結局在本條保存並於B07-22連回。"),
"B07-24":([], "52L–53R冢宰劉紫岩僅兩次服用為同患者，下一陶天爵案起於53R第3欄。"),
"B08-13":([], "73L唐儀部至面色黃中見青；下一儀部李杜川另案。"),
"B08-15":([], "75R–L太守朱陽山，至一劑即愈。75L附小字製黃連註另存，不把後陽山之內誤作同一患者。"),
"B08-18":([], "77R–L徐道夫之母至諸病悉愈；後向使泥于痛無補法為評論。婦人懷抱鬱結另案。"),
"B08-19":([], "77L婦人懷抱鬱結至而愈，後前症補劑中加木香吳茱萸係兩案比較評。"),
"B08-20":([], "78L譚侍御至而瘥；230R–L B15-12同名同病同方另門重現，交主線對應。"),
"B08-21":([], "78L–79R同一儒者反覆發作，治至不再發；79R下接編者自述自己喜熱飲食另分層，不歸此患者。"),
"B08-22":([], "79R–79L另一男子至而愈，後此症止虛而少寒候為評，次男子食少胸滿另起。"),
"B09-02":([], "82L–84R（83頁重攝/同頁圖，保留PDF坐標）張汝翰至形體充；後此症若不用前丸多變為一般預測，非已發症。84L予少年另主體。"),
"B09-11":([], "88L許學士云，予授二神丸屬許學士直接引語，不是薛己施治；其後蓋治法虛則補其母醫論不算新案。"),
"B09-12":([], "89L予少季悞服庸醫後取效，前文先許學士、嚴用和論述，繼而評者重述自身經歷；不列薛氏親診。"),
"B09-17":([("便頻濁","小便頻濁","101R第3欄末小、第4欄首便，漏字小。")], "101R一儒者至諸症悉愈；州同韓用之另案。"),
"B10-01":([], "107L王浚川至一劑頓愈，下一趙吏部文鄉另起。"),
"B10-03":([], "108L–109R一儒者至元氣復，後此症若中氣虛弱者為泛論，不當作此人新增用藥。"),
"B10-04":([], "109R–L一上舍至而愈，後腿足浮腫或焮腫寒熱嘔吐亦用前藥為條件/經驗補語，另存原位，不新增患者。"),
"B10-05":([], "109L–110R胡濟之連續治療及轉歸完整。"),
"B10-06":([], "110R–L一上舍未採納建議，仍服前藥，果然指預告日間殞命；下一余母太宜人另患者，勿接到前案。"),
"B10-11":([("生諸經","生〔養？〕諸經","116R第6欄3200px可見生字後尚一字，形似養，四庫卷20 L870作生發；保留疑。")], "116R楊君爵不信未用建議；果患前症而殁是結果。116L脾腎虧損停食泄瀉新門。"),
"B10-16":([], "120L–121R即立齋先生案中亦言，係評者轉引李少宰泄瀉變黃疸，和217R–L B14-29及B05-19同姓名情節；不另計一患者。"),
"B10-17":([], "121R柴黼庵至瀉脹亦愈，後此症若濕熱壅滯為辨證泛論，並非此病例續發。"),
"B10-18":([], "121L–122R吳北川至而愈；122R明載「此條原刻於咳嗽門，予移入於此」，編者移入傷酒一類。是跨門回接的直接證據，原文另存。"),
"B10-20":([], "122L–123R一儒者至胃強脾健而愈，下一男子另案。"),
"B10-21":([], "123R一男子至而愈，後若脾氣鬱滯泛論。B05-03同一物理案位。"),
"B10-22":([("終踐余言","始終踐余言","123L第五欄幾至危殆始終踐余言，漏始字；原印字序保留。")], "123L羽士至而愈，後蓋化氣之劑以下編者評；不把前期拒絕建議當已接受。")
}
roles={
"B07-06":"teacher_self_report",
"B07-09":"compiled_early_source_family_case",
"B07-19":"recommendation_outcome_not_reported",
"B07-20":"recommendation_outcome_not_reported",
"B07-22":"compiled_case_shared_outcome_B07_23",
"B07-23":"compiled_case_shared_outcome_B07_22",
"B09-11":"quoted_xu_xueshi_case",
"B09-12":"annotator_self_experience",
"B10-16":"editorial_reference_to_prior_case",
"B10-18":"compiled_case_with_relocation_evidence"
}
out=[]
for key,(chg,note) in spec.items():
 k="HCH-S2-"+key;r=rows[k];old=r["passage"];new=old
 for a,b,why in chg:
  if key=="B09-06" and a=="每加劇" and False:
   assert new.count(a)==2;new=new.replace(a,b)
  else:
   assert new.count(a)==1,(key,a);new=new.replace(a,b)
 out.append({"source_record_id":k,"frozen_source_record":r["frozen_source_record"],"source_pdf":r["source_image_or_pdf"][0].split("#")[0],"location":r["location"],"old_passage":old,"revised_full_passage":new,"corrections":[{"old":a,"new":b,"evidence":why} for a,b,why in chg],"change_status":"material_correction" if chg else "image_variant_or_boundary_confirmed","source_early_parallel":links.get(k,{}).get("source_url"),"attribution":r["speaker_or_clinician_as_recorded"],"attribution_after_review":roles.get(key,"compiled_case_narrator_unconfirmed"),"boundary_notes":[note],"not_new_case":True})
p=Path("follow-b12/qa15");(p/"FULL_PASSAGES.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out))
print(len(out),sum(len(x["revised_full_passage"]) for x in out),sum(len(x["corrections"]) for x in out))
