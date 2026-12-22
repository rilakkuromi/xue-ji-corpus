import json
from pathlib import Path
rows={r["source_record_id"]:r for r in map(json.loads,open("myla-extra/HCH.jsonl"))}
links={r["source_record_id"]:r for r in map(json.loads,open("follow-b12/source_map2/CANDIDATE_LINKS.jsonl"))}
spec={
"B06-08":([("於今十有二年矣。","於今十有二年矣。初猶間服豨薟丸并酒。","27R第5欄末漏句；下接見一友人。")],"26L–27R手指麻軟為評者本人病程，讀先生訓自調養；與下一友人病例相連，不將評者或友人誤作薛氏親診。"),
"B06-09":([], "27R–27L一友人服藥後不能步履、改服後健為見聞；尾遂棄勿復服回到評者本人反思，與前B06-08自述分層。"),
"B06-10":([], "28L–29R明載醫家陳月坡加減丸藥余；患者敘者本人、施治陳月坡，非薛氏。"),
"B06-15":([("靜以聽之爾","靜以聽之而已","34R首欄而已。")],"33L–34R官邸用藥習慣，非具體新獨立患者事件；後如高僉憲者是假設，不納入。"),
"B07-02":([], "38L–39R余長兒寅錫嘗為余言自述，敘者之子，未署處方者；不入薛己親診。"),
"B07-03":([("其後或勞後","其後或勞役","39L第1欄末役。")],"秀才劉允功因勞角色重複發作、前藥隨愈均同一患者，後凡人形體壯偉泛論非另案。"),
"B07-04":([], "40L–41R馮開之先生暮年見聞，卒中以亡，未有治法或診者，另案顧斐齋始於41R次欄。"),
"B07-21":([("皮膚赤色","皮膚赤〔暈？〕","50L第7欄色字實非清楚色，形似暈，保留疑。")],"50L–51R出處完整，治之止，未見轉歸不補寫愈。"),
"B07-25":([("妾，體素多痰，患頭暈，痰甚","妾媵素多，時患頭暈，痰甚","53R第3欄3000px局部，妾後字媵，四庫卷23 L334–337及《明醫雜著》電子本同讀；素多後有時。"),("氣憊頭暈","氣惱頭暈","53R第2欄（由左數）氣惱原印，四庫同。")],"患者為陶天爵（多妾媵）而非陶天爵之妾；正文其後因房勞，與四庫卷23及續名醫類案相合。53R案至而愈，下一若人氣高起一般醫論。"),
"B07-27":([], "54L一男子素腎虛至而愈完整，後愚按經云醫論非患者；與54R一儒者不混。"),
"B08-02":([], "63L予從弟履中，醫者金尚明明署，敘事者旁觀；童便及其後俗治對比非同一診者。與26R同名從弟見聞有對應線索，不先合併。"),
"B08-03":([("少乖不知醫","少季不知醫","64R第6欄季非乖。")],"評者泛述平生病症，非可單立具體患者段，末比守先生之教。"),
"B08-05":([], "65R先大夫老年苦痢，編者父親見聞，未載敘者親診；與後陸九芝及陸文學為分立患者。"),
"B08-06":([], "65R–L姊丈陸九芝、比部，藥後二三年歿；非作者診治，後余甥孫陸文學另案。"),
"B11-02":([], "125R–L由本草論至予嘗因傷生冷自服不適，評者個人經驗，不是薛氏施治。下予中氣正傷時偶食犬肉另段。"),
"B11-10":([], "131R屠九峰瀉而口渴到果患疽而歿，前段未施用所勸壯水治法，不能把建議當已用；後王節齋曰醫論。"),
"B11-12":([], "134L一儒者其後飲食失宜復發，仍同一患者；案末附論痞積傷食另起。"),
"B11-20":([], "150L王荊山至而愈為單一病例；150L末同一痢也至151R讀者詳之乃比較崔司空、上舍、邊太常既有病例的後評，不把三個提及者重計或王荊山再分類。"),
"B11-24":([("李宜齋","李宜散","152L第5欄3000px局部散而非齋。")],"152L–153R血痢漸愈、因怒復作至而愈同一人。余聲部未定。"),
"B13-02":([], "177R–L此兩條為前兩病例結果對照，非第四患者。"),
"B13-04":([], "178R現症皆脾病至自求禍也係前病例後評，非另案。"),
"B13-05":([], "178L右四欄一儒者獨立起、而愈止；下一欄余甥范允迪獨立起，極相似但原書排版為兩段；不把兩者直接合併。"),
"B13-06":([], "178L左四欄余甥范允迪，較前一儒者增加親屬、實名，脾肺腎虛與脾胃腎虛差異真見；兩段相鄰未重署敘者身份，但四庫卷21 L744–747為無名儒者、卷23 L649–652為甥范允廸，來源章不同，留雙位置供主線判別。"),
"B13-12":([], "181L–182R先生動言滋化源全段泛評，無一特定患者。"),
"B13-30":([], "195L–196R考功楊朴菴至而愈為完整病例，後一儒者體肥善飲另案。"),
"B13-31":([("殊無交涉。","殊無交涉，今移入痰嗽後。","196R末欄至196L第1欄跨頁漏錄。")],"編者明示原載暑濕移入痰嗽後，與病案治之而愈段分層；提供跨門去重證據。"),
"B14-01":([], "196L陳子忠服二味丸為本人據轉述東垣醫論制用；余為建議者，無源定位。"),
"B14-02":([], "196L–197R徽州江商至已而果然為患者病程終；後內經至多有復生者屬泛論與未具個體的治驗，不另入。"),
"B05-14":([], "207R–L江節夫至後果然；相鄰評語復稱江孝廉，原書指同一病例，不另計。"),
"B14-14":([], "同B05-14同一原圖；相鄰評語復稱江孝廉。"),
"B05-15":([], "207L–208R經事不調的婦人至而愈，與B14-15同位；相鄰耳前後結核為另一婦人，不共享患者。"),
"B14-15":([], "同B05-15同位置。"),
"B05-16":([], "208R第二次治療末加羌活原印清楚，B14-16芍藥誤。同一婦人恚怒復發，不拆病程。詳見外科樞要是原附索引。"),
"B14-16":([("桔梗芍藥","桔梗羌活","208R第5欄羌活，B05-16回圖正確。")],"同B05-16，詳見外科樞要。"),
"B14-25":([], "212R–L陰陽絡傷及壯火補土全段一般醫論，無具體患者。"),
"B14-33":([], "220R–L李北川簽稱、捫熱按冷、服四劑而愈；次文選姚海山另案。"),
"B14-34":([("而痊","而瘥","220L第5欄瘥。")], "220L文選姚海山至而瘥，前後兩治為同患者。"),
"B15-12":([("而痊","而瘥","230L第2欄瘥。")], "230R–L譚侍御每頭痛必吐清水至而瘥。後商儀部乃另案。"),
"B15-20":([], "236L劉大參素症與反服後陰竅作痛為同一患者，不將後果當初發。"),
"B15-33":([], "241L–242R評者記賀岳案例，自己有妊的內人為另一患者，轉告不具名醫者如賀法施治後生長子寅錫；敘者非親自施治、非薛親診。與B07-02寅錫之父敘述可串接。"),
"B15-34":([], "242R予家僕婦所目擊，草澤醫人教取白蘿蔔子，施治者非薛氏。與前敘者內人兩段獨立。"),
"B16-04":([], "253L–254R丹溪心法載，丹溪建議養陰，患者不信，近四十患癘死；非薛氏親診。後予當年為編者自述。"),
"B17-T06":([], "273L–274R少時白濁自述，列他人用藥無效，不治自愈，非薛親診。"),
"B17-T22":([], "282R弱冠之後受累二三十年與其症乍愈乍發為評者一貫自述，接續後觀親友泛述不拆患者。"),
"B17-T27":([("胸滿嗽痰","胸滿唾痰","288R第5欄3000px原印唾。")],"288R–L張禹功病例至而愈止，後一老儒另案。")
}
roles={
"B06-08":"annotator_self_narrative","B06-09":"annotator_other_person_witness","B06-10":"patient_self_report_other_physician","B06-15":"general_self_regimen_not_case",
"B07-02":"annotator_family_report","B07-04":"biographical_witness_no_treatment","B07-25":"compiled_case_patient_tao_tianjue_not_concubine",
"B08-02":"annotator_family_witness_other_physician","B08-03":"general_self_observation_not_case","B08-05":"annotator_family_witness","B08-06":"annotator_family_witness",
"B11-02":"annotator_self_adverse_experience","B11-20":"case_plus_editorial_comparison","B13-02":"editorial_comparison_not_case","B13-04":"editorial_commentary_not_case","B13-05":"compiled_case_anonymous_patient","B13-06":"compiled_case_named_nephew_narrator_unconfirmed","B13-12":"editorial_general_not_case","B13-31":"compiled_case_plus_relocation_note","B14-02":"compiled_case_plus_general_discussion","B14-25":"general_editorial_not_case","B15-33":"annotator_family_witness_other_physician","B15-34":"eyewitness_other_physician","B16-04":"quoted_danxi_case","B17-T06":"annotator_self_no_successful_treatment","B17-T22":"annotator_self_narrative"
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
p=Path("follow-b12/qa14");(p/"FULL_PASSAGES.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in out))
print(len(out),sum(len(x["revised_full_passage"]) for x in out),sum(len(x["corrections"]) for x in out))
