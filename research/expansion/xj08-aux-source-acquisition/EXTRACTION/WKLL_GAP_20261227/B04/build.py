import json,hashlib,re
from pathlib import Path
from lxml import html
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--source-dir',required=True)
parser.add_argument('--zzzs108',required=True)
parser.add_argument('--out',required=True)
args=parser.parse_args()
ROOT=Path(args.source_dir)
OUT=Path(args.out); OUT.mkdir(parents=True,exist_ok=True)
def get(p):
 a=[];v=h=''
 for i,e in enumerate(html.parse(str(p)).xpath('//main/*'),1):
  t=e.text_content().strip()
  if e.tag=='h1':v=t
  if e.tag=='h2':h=t
  a.append(dict(dom_index=i,volume=v,section=h,text=t))
 return a
wkll=get(ROOT/'外科理例.html');wkxf=get(ROOT/'外科心法.html')
# source blocks retain complete electronic text, including shared outcomes and editorial comments.
# Quotes below are independently read from the actual prints, not synthesized modern prescriptions.
items=[
(513,281,'XJ08-WKXF-JC-L0343-1','87R','20R','患瘰癧延至胸腋膿水淋漓','一婦人患瘰癧延至胸腋膿水淋漓日久五心煩熱肢體疼痛頭目昏重心忪頰赤口乾咽燥發熱盜汗食少嗜臥月水不調臍腹作痛予謂非瘡故乃血虛而然也服逍遙散月餘少可更服八珍湯加牡丹皮香附子又月餘而經通再加黃耆白蘞兩月餘而愈','理例87R明見全案；與20R後室女及月水不行婦三患者相連但不同。'),
(514,347,'XJ08-WKXF-JC-L0425-1','87R','35L','沈氏室','沈氏室患瘰癧久而不消自汗惡寒此氣血俱虛也遂以十全大補湯月餘而潰然堅核雖取而瘡口不斂更灸以豆豉餅仍與前藥加烏藥香附兩月而愈','早圖取非電子散；理例匿名，保留沈氏室身份；後大抵等通論非個人轉歸。'),
(518,354,'XJ08-WKXF-JC-L0432-1','88R','38L','一婦年二十耳下結核','一婦年二十耳下結核經水每過期午後頭痛服頭風藥愈盛予以八珍湯加柴胡地骨皮二十餘劑而愈','原圖頭風藥、二十餘劑，理例頭痛藥、二十餘貼；非下一楊文魁。'),
(535,353,'XJ08-WKXF-JC-L0431-1','89L–90R','38R','汪中翰姪','汪中翰姪年及二十耳下患癧焮痛左關脈數此肝經風熱所致以荊防敗毒散三貼表症悉退再與散腫潰堅丸月餘而平復','理例匿名年二十，保留早本親屬名；與汪中翰側室非同一患者。'),
(545,350,'XJ08-WKXF-JC-L0428-1','91R','37R–37L','田氏婦','田氏婦年踰三十患瘰癧已潰不愈與八珍湯加柴胡地骨夏枯草香附貝母五十餘劑形氣漸轉更與必效散二服瘡口遂合惟氣血未平再用前藥三十餘劑而平','早圖具名，後田生執此散不問虛實概治人是評述，不另建立具體患者；理例匿名。'),
(551,349,'XJ08-WKXF-JC-L0427-1','91L','36L–37R','忽肩背痛不能回顧','一婦人患瘰癧不消膿清不斂予以八珍湯治之少愈忽肩背痛不能回顧此膀胱經氣鬱所致當以防風通氣湯治之','早源完整段見電子字段，圖36L–37R確見病程及末二劑而愈；理例省經脈長論。早圖其後又一婦流注潰久忽發熱而斃，另一患者，不可掛於前婦。'),
(552,272,'XJ08-WKXF-JC-L0333-1','92R','18R','久而不消','一男子神勞多怒頸腫一塊久而不消諸藥不應予以八珍湯加柴胡香附每日更隔蒜灸數壯及日飲遠志酒二三盞而漸消','早圖「消」非現行碼俏；後續名醫類案WYG055 L488-491明署薛立齋，已有B86候選。理例、準繩匿名是同源平行，不另計。'),
(553,282,'XJ08-WKXF-JC-L0344-2','92R','20R左端','一婦人月水不行','一婦人月水不行潮熱咳嗽肌體日瘦胸膈不利頸腫一塊日久不消亦服前藥熱退腫消經行而愈','早本明分前一瘰癧婦、室女臂腫、此婦；理例將前藥展開為逍遙散、八珍加味及後增黃耆白蘞。早本第一婦療程經通在又月餘，第三婦未記獨立療程；晚引不可逆填早本第三婦精確日數。'),
(554,354,'XJ08-WKXF-JC-L0432-2','92R','38L','楊文魁','楊文魁年踰三十每勞心過度頸腫發熱服敗毒散愈盛予以補中益氣湯數劑而消','確定原圖姓名，理例匿名改數貼。另天泡瘡亦有楊文魁，但不同發病，不自動合併。'),
(556,345,'XJ08-WKXF-JC-L0422-1','92L','35R–35L','一男子耳內出膿','一男子耳內出膿或痛或癢服聰耳益氣湯不應服防風通聖散愈盛予以補腎丸治之而愈','早圖男子，理例一人。理例後機按為汪機編者評語，不能當作案文或據其名判整案汪氏診。'),
(559,314,'XJ08-WKXF-JC-L0386-1/2/3','93R','30R','梁閣老孫／靳閣老子／吾鄉徐內翰子','梁閣老孫甫周歲項患胎毒予候其有膿刺之膿出碗許乳食如常用托裏藥月餘而愈靳閣老子亦患此待膿自出幾至不救吾鄉徐內翰子患痘毒及時針刺毒不內侵數日而愈','原圖予候（現電子予俟）；早本三人，理例及準繩只兩人，匿名，第二亦未明死亡；徐子不可接至靳子後作同一病程。'),
(561,313,'XJ08-WKXF-JC-L0383-1/2/3','93R','29R–29L','蘇州施二守弟／又一人／劉璽','蘇州施二守弟項下患毒膿已成因畏針焮延至胸赤如霞其脈滑數飲食不進月餘不寐甚倦予密針之膿出即睡覺而思食用托裏藥兩月餘而愈又一人患此及時針刺數日而愈劉璽素虛患此不針潰透頷頰氣血愈虛竟不救','關鍵字「弟」非電子「梯」，理例匿名三人結果明分二愈一不救。早《外科精要》05933卷中67L作二守施希祿；病程強平行，親屬身份/姓名不強行合併。'),
(571,351,'XJ08-WKXF-JC-L0429-1/2','94L','37L','一男子因怒耳下及缺盆／又一婦','一男子因怒耳下及缺盆患癧潰延腋下形氣頗實瘡口不合以散腫潰堅丸治之而愈又一婦患此氣血不弱亦服此丸其核並消而瘡口不斂更以十全大補湯及灸以豆豉餅始痊','早本兩人，理例一人，第二婦不應納入第一男的後續療程。'),
(583,352,'XJ08-WKXF-JC-L0430-1','96L','38R','廣東陳方伯子','廣東陳方伯子遠途勞倦發熱脈大無力耳下患腫此勞損症也飲補中益氣湯自然熱退腫消若專攻毒則有虛虛之禍彼不聽服降火藥及必效散果吐瀉不食而死','原圖稱陳方伯子，理例匿名。補中益氣是建議未實服，不應當作獲效；末死亡為不聽另服。'),
]
# 559 source actually find by unique anchor rather than assume DOM
for j,p in enumerate(wkxf):
 if '梁閣老孫' in p['text']:
  print('verified 梁閣老孫 DOM',j+1)
  items=[(i,j+1 if i==559 else k,*rest) for i,k,*rest in items]
rows=[]
for i,k,c,wp,xp,anchor,read,notes in items:
 rows.append(dict(record_id=f'WKLL-B04-{i}',wkll=wkll[i-1],wkll_print={'asset_id':920862383,'pdf_pages':wp,'review':'printed passage checked; electronic text preserved separately'},wkxf=wkxf[k-1],wkxf_print={'asset_id':884019427,'pdf_pages':xp,'anchor':anchor,'image_reading':read,'reading_scope':'complete patient narrative unless anchor excerpt explicitly noted; punctuation and common variant forms not diplomatic final'},mainline_candidate_ids=([c] if '/' not in c else [c.split('/')[0]]+[c.split('/')[0].rsplit('-',1)[0]+'-'+z for z in c.split('/')[1:]]),attribution='early Xue self-authored book parallel; actual narrator layer/attribution preserved; no final identity count',note=notes))
# preserve three-witness lacuna; never infer missing text from a different chapter
rows.append(dict(record_id='WKLL-B04-580',wkll=wkll[579],status='incomplete_printed_fragment_no_patient_count',actual_text='一人耳後漫腫',witnesses=[{'asset_id':920862383,'location':'NCL-06028 PDF96R, from right col10 (blank remainder to next ruled column)'},{'asset_id':947881937,'location':'NLC011-411999023584-546 PDF21R, same printed blank'},{'asset_id':947881945,'location':'ZJLib-...-3 PDF46 single leaf, same printed blank'}],left_neighbor=wkll[578],right_neighbor=wkll[580],note='三館不同實物同一文字留白。僅存六字不補寫；四卷同書一人耳後漫腫作痛有完整病程，CORE卷二P112-1已有，但不等同卷三殘句。不能計為新患者或用近似案補足。'))
(OUT/'SOURCE_ALIGNMENT.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
# fixed exact Kanripo lines (including page marker and surrounding context)
zi=Path(args.zzzs108).read_text().splitlines()
(OUT/'ZZZS_WYG108_L149-189.txt').write_text('\n'.join(f'{i}: {zi[i-1]}' for i in range(149,190))+'\n')
print('records',len(rows),'unique positions',len(set(x['record_id'] for x in rows)))
