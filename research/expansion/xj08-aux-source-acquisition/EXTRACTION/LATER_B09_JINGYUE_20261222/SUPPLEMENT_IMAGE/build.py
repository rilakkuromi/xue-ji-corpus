import json
from pathlib import Path
s={int(x['id'].split('-')[-1]):x for x in map(json.loads,open('selected.jsonl'))}
def p(i,vol,page,tail,annotation,edits=None,splits=None):
 x=s[i];t=x['source_paragraph'];R={'source_record_id':x['id'],'base_source_paragraph':t,'asset':'CADAL06055409.djvu' if vol==46 else 'CADAL06055410.djvu','physical_pages':page,'source_attribution':tail,'observations':annotation,'edits':edits or [],'subspans':[],'status':'image-confirmed source witness; not net-new case decision'}
 for k,(begin,end,role,coord) in enumerate(splits or [('','',tail,page)],1):
  a=t.index(begin) if begin else 0;b=t.index(end,a) if end else len(t)
  R['subspans'].append({'subspan_id':x['id']+f'-S{k:02}','source_offset_start':a,'source_offset_end_exclusive':b,'source_text':t[a:b],'role':role,'physical_location':coord})
 return R
R=[
p(17,46,'116–117','薛按','p116第4欄「張宜人」起，p117第1欄「不救」後小字薛按。電子作年逾六十，原圖同義寫「年踰六十」。人物與前一王安人不相混。',splits=[('張宜人','（薛按）','薛按具體患者','116c4中–117c1')]),
p(18,46,'124–125','立齋引論中的兩個死亡例，診治者未署','原頁兩個圈號清楚分界；壬午仲冬金臺一男子及辛卯冬一吏均誤服後死亡。羅謙甫是後文所稱方法著者，不因「立齋曰」就認定兩案薛己施治。保留其前後理論。',splits=[('壬午仲冬','辛卯冬','病例見聞／施治者未署','124c6末–c8'),('辛卯冬','夫盛暑','病例見聞／施治者未署','124c8末–125c1')]),
p(74,47,'70–71；68、74為組首尾','立齋曰，後薛按','原圖70第8欄陸司廳子起，71第4欄末膿盡脈澁而愈；68立齋曰、74薛按建立組聲部。瓜蔞仁字樣原圖作瓜；電子本作栝蔞仁。',edits=[{'electronic':'栝蔞仁','scan':'瓜蔞仁','location':'71c3','type':'variant spelling'}]),
p(92,47,'91第3–6欄；92第3欄組末','薛按組','「一婦人」獨立於前男子與後產婦。圖明確太乙膏丸，電子漏「丸」；原書瓜蔞，忠實保留底本差異。',edits=[{'electronic':'太乙膏三錢','scan':'太乙膏丸三錢','location':'91c4','type':'missing character or variant'},{'electronic':'栝蔞','scan':'瓜蔞','location':'91c5','type':'variant spelling'}]),
p(139,47,'155第2欄末–第7欄；158結俱薛按','俱薛按','原圖「一儒者」由前童子另起，到換肌消毒散而愈截止。疹形一字先留原電「㿔」未強校；乾為干之異寫。後一「一人患此」另案。'),
p(163,47,'185第1欄末–第4欄；186第4欄組末','俱薛按','原圖「一男子患足跟瘡腫痛」起，自分必死是患者預期，實際兩月餘而愈；不可將預期死作實際轉歸，後一婦人另起。'),
p(199,47,'231第8欄–232第2欄','俱薛按','一小兒遍身皆赤為具體患者，圈號後「嘗治小兒丹毒便秘或煩躁者」是經驗總述，不能計為第二具體患者。',splits=[('一小兒','嘗治小兒','具體患者','231c8中–232c1首'),('嘗治小兒','（俱薛按）','經驗性合述／不獨立計患者','232c1–2')]),
p(206,47,'242–245','俱薛按','四個患者在242–244有圈號，245第1欄末俱薛按。原圖「庥／庥子」兩處均疣；「尤以為」原圖猶以為，「余皆」原圖餘皆。沈氏字暫保留電子，不強作校名。',edits=[{'electronic':'齧爪生庥','scan':'齧爪生疣','location':'243c2','type':'semantic transcription mismatch'},{'electronic':'一庥子','scan':'一疣子','location':'243c6','type':'semantic transcription mismatch'},{'electronic':'尤以為','scan':'猶以為','location':'243c5','type':'variant/typo'},{'electronic':'余皆','scan':'餘皆','location':'242c4','type':'pronoun vs remainder'}],splits=[('府庠朱宏仁','府庠沈嫗文','具體患者','242c3–5'),('府庠沈嫗文','一男子，小腹','具體患者','242c5末–243c4'),('一男子，小腹','一婦人，左手背','具體患者','243c4末–244c2'),('一婦人，左手背','（俱薛按）','具體患者','244c2末–245c1')])]
Path('supplement/IMAGE_SUBSPANS.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in R))
print(len(R),sum(len(r['subspans']) for r in R),sum(len(r['base_source_paragraph']) for r in R))
