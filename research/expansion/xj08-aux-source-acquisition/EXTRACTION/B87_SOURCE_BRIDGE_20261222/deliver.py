import json,re,zipfile,hashlib,collections
from pathlib import Path
D=Path('b87-bridge');O=D/'delivery';O.mkdir(exist_ok=True)
A={x['anchor_id']:x for x in map(json.loads,open(D/'anchors.jsonl'))};P={x['anchor_id']:x for x in map(json.loads,open(D/'provisional.jsonl'))};R={x['anchor_id']:x for x in map(json.loads,open(D/'all_matches.jsonl'))};S={x['anchor_id']:x for x in map(json.loads,open(D/'secondary.jsonl'))}
L=zipfile.ZipFile('jiyin-b01/zzzs.zip');E=zipfile.ZipFile('follow-b04/xue-wyg.zip')
def load(z):
 return {int(f[-7:-4]):z.read(f) for f in z.namelist() if re.search(r'_\d{3}\.txt$',f)}
late=load(L);early=load(E)
def blk(v,a,b,old=False):
 f=(early if old else late)[v];ls=f.decode().splitlines();ref='051f31b57f1d75235813ede19ab715293d124598' if old else '1c2e07fc6926d414b27425a2edc3865776cfc3a4';r='KR3e0070' if old else 'KR3e0078';raw='\n'.join(ls[a-1:b])
 return dict(volume=v,lines=[a,b],raw=raw,file_sha256=hashlib.sha256(f).hexdigest(),source_url=f'https://github.com/kanripo/{r}/blob/{ref}/{r}_{v:03d}.txt#L{a}-L{b}')
def key(s):return 'XJ08-ZZZS-WYG'+s
notes={
'061-B87-W0887-A001':('UNRESOLVED_VOICE','19歲女子完整；後另男子。卷061近後明署薛愚意別按，前予不可自動認薛，早出處未定位。',[],[],(61,891,895)),
'066-B87-W0026-A002':('SPLIT_TWO','機切合併兩位妊婦。早原各有獨立段：首下血發熱、次妊六月每怒下血。',[('一妊娠六月', '第二位患者')],[(36,374,377),(36,401,405)],(66,64,71)),
'066-B87-W0778-A002':('CONTINUATION_OTHER_DOCTOR','一女是丹溪治懷妊六月發癇患者所產女，非新患兒。由833丹治起至843愈；845後薛瘈瘲是下節通論，不續入丹溪舊案。',[('　　　瘈瘲','下一節醫論')],[],(66,833,855)),
'069-B87-W0914-A001':('EARLY_PARALLEL','與婦人良方43卷174–176完整平行，後947另起另一產婦。',[],[(43,174,176)],(69,944,947)),
'069-B87-W1094-A003':('OTHER_DOCTOR_EXPLICIT','吳茭山治，與此前薛氏產婦分開；後A004/A005沿吳氏組，勿作薛親診。',[],[],(69,1139,1147)),
'095-B87-W0086-A001':('SPLIT_TWO','機切合併小兒患痞癖、另一小兒患痞結。保嬰撮要58卷516–519、533–535各自獨立，中間尚有其他患者。',[('小兒患痞結服尅滯','第二位患者')],[(58,516,519),(58,533,535)],(95,148,156)),
'105-B87-W0386-A005':('SPLIT_THREE_MIXED','虞恒德、儒醫李生、薛氏張廷用三名患者三個醫者層。後一原書外科樞要14卷494–497直接平行；前兩不可歸薛。',[('儒醫¶\n李生','李生案'),('薛已治通¶\n府張廷用','薛氏案')],[(14,494,497)],(105,441,459)),
'107-B87-W0081-A004':('WKL_SOURCE_UNCERTAIN','外科理例卷四164原段，早書含汪機按語又收薛心法，無明署勿定薛親診；尚未定點回圖該段。',[],[],(107,122,123)),
'107-B87-W0081-A005':('SPLIT_TWO','兩位患者，第二是俞黃門。首見外科理例卷四165；編纂歸屬未決。',[('俞黄門','另一患者')],[],(107,125,131)),
'107-B87-W0462-A001':('UNRESOLVED_VOICE','或問頤發段，嘗見一婦為見聞而非敘述者親診；醫者另開瘡，死亡。469又一人為另一見聞；470才開始薛痄腮。',[],[],(107,460,471)),
'107-B87-W0462-A003':('SPLIT_FOUR','合併匿名患者加陳用之、盧懋樹、熊棟卿四人。後三早本外科樞要14卷219–228有完整獨立案，首匿名本源仍待定。',[('地官陳用之','第二位'),('上舍盧懋樹','第三位'),('上舍熊棟卿','第四位')],[(14,219,222),(14,224,225),(14,226,228)],(107,491,508)),
'107-B87-W0722-A001':('SPLIT_THREE_MIXED','或問耳後毒24歲為問答匿名，勿歸薛；張通府（外科理例三118），羅宗伯另案，作者層待定。',[('張通府','第二位'),('羅宗伯','第三位')],[],(107,723,737)),
'107-B87-W0722-A003':('SPLIT_CASE_DOCTRINE_CASE','仲冬拒寒劑之死為單例，744總論、746薛耳瘡醫論後751另起姚海山。早本14卷48–50為文選姚海山，晚本候選。',[('　　　總論','醫論'),('候選姚海山','第二位患者')],[(14,48,50)],(107,739,753)),
'107-B87-W0722-A004':('SPLIT_TWO','儒者與舉人毛石峰子分開；早書肝火傷血／晚書傷筋，早書毛子二十／晚二十二，原異文保留。',[('舉人毛石峰','第二位')],[(14,51,53),(14,54,56)],(107,753,758)),
'107-B87-W0722-A009':('EARLY_PARALLEL','婦人耳內腫痛早期外科樞要及婦人良方24卷；先後諸證為同案。',[],[(48,243,246)],(107,771,775)),
'110-B87-W0107-A002':('WKL_SOURCE_UNCERTAIN','原刻NCL06028第118幅右末起、左續。一人年踰三十與下個腹癰分立；齊氏/河間為引醫論不能當施治者。',[],[],(110,143,148)),
'110-B87-W0107-A003':('WKL_SOURCE_UNCERTAIN','原刻第118幅左半葉另起一人腹癰，河間是被引用理法，非自動親診。',[],[],(110,148,153)),
'111-B87-W0191-A005':('WKL_SOURCE_UNCERTAIN','原刻第112幅右半葉一人膿未成大痛，內疏藥並小字此因治不應而處也（晚本內消）；不同於下一案。',[],[],(111,200,201)),
'111-B87-W0191-A006':('WKL_SOURCE_UNCERTAIN','原刻第112幅右半葉一人潰而痛不止，與前案有隔案，中間尚有腫痛日晡等患者。',[],[],(111,202,203)),
'111-B87-W0191-A009':('WKL_SOURCE_UNCERTAIN','原刻第112幅右末跨左首，一人服尅伐藥，非此前兩名病人。',[],[],(111,228,229)),
'111-B87-W0552-A003':('SPLIT_THREE_MIXED','婁嘗治一男子為婁全善，薛庶吉士劉華甫、州守姜節甫另外兩案，後兩可回原外科樞要。',[('薛庶吉士','第二位患者'),('州守姜','第三位患者')],[(15,298,302),(15,303,310)],(111,608,624)),
'112-B87-W0250-A002':('WKL_SOURCE_UNCERTAIN','汪機編外科理例卷五218完整平行，夏病與秋復起同一患者。最近署薛不是充分親診證據，未定位原刻該段。',[],[],(112,288,292)),
'112-B87-W0250-A003':('WKL_SOURCE_UNCERTAIN','外科理例卷五227完整平行，齊氏被引用而非明確施治者；未定位原刻該段。',[],[],(112,292,299)),
'114-B87-W0538-A001':('WKL_SOURCE_UNCERTAIN','06028原刻第79幅左半葉明見一婦表邪已解、脈滑而數、托裏消毒散及小字此憑脈也。晚書標和榮衛，不是人名。',[],[],(114,542,543)),
'114-B87-W0218-A004':('SPLIT_TWO','儒者腐骨疽與上舍王廷璋兩人；早書14卷851–854、855–857分立，晚書失調補／早書失於調理。',[('上舍王廷璋','第二位患者')],[(14,851,854),(14,855,857)],(114,306,312)),
'117-B87-W0673-A006':('EARLY_PARALLEL_VARIANT','明確死亡而非成功治療；早外科樞要15卷868–870作作嘔，晚證治準繩作作渴，另潮濕／潮熱異文。',[],[(15,868,870)],(117,715,717)),
}
# Direct source-based family / other physicians (independent of mechanical span count)
family={
'076-B87-W0466-A006':('BROTHER_REPORTED','先兄施治；前後十四歲、八歲為另外兩患兒。',61,311,315),
'085-B87-W0164-A001':('FATHER_REPORTED','先君施治，敘述者非直接施治者。',71,227,228),
'085-B87-W0164-A002':('EARLY_PARALLEL','另外一兒出痘發狂，與先君前案分離；早原237–239。',71,237,239),
'085-B87-W0164-A003':('EARLY_PARALLEL','另一痘愈後發狂患兒死亡；後續初發熱便妄見等為通論。',71,249,253),
'085-B87-W0269-A006':('FATHER_REPORTED','先君謂氣血不足。',73,80,81),
'085-B87-W0269-A007':('FATHER_REPORTED','先君謂心小腸實熱，與前案不同患兒。',73,82,84),
'085-B87-W0269-A010':('OTHER_DOCTOR_EXPLICIT','御醫錢春林；晚書省止瘡，早書至八日不能止瘡不能起。溺血為下小節。',73,161,164),
'086-B87-W0448-A001':('FATHER_REPORTED','十三至十五歲同一患兒；至愈止。先君每見嬰兒以下一般經驗，不併入病例。',73,333,337),
'086-B87-W0448-A002':('FATHER_REPORTED','先君用藥，與前後分開。',73,341,344),
'086-B87-W0448-A003':('FATHER_REPORTED','先君用藥，停食泄瀉後腰痛。',73,345,347),
'086-B87-W0448-A004':('FATHER_REPORTED_VARIANT','九至十歲同一人，四庫早本加肉桂半錢、證治準繩作加桂附半錢；晚案後加味地黃丸方不作患者新治療。',73,352,356),
}
others={
'055-B87-W0605-A003':'許學士親診，非薛',
'055-B87-W0605-A004':'前後許學士組，未明署薛，許公亦出現',
'057-B87-W0042-A001':'子和明署',
'065-B87-W0708-A003':'本事方所載，非薛署；濟陰綱目及此卷載此方',
'065-B87-W0708-A004':'陳良甫/陳方甫異寫，非薛',
'066-B87-W0367-A003':'石山明署',
'066-B87-W0778-A001':'丹治，次A002生女不是新患者，完整833–843',
'067-B87-W0143-A001':'丹溪轉胞組，四十一歲婦',
'067-B87-W0143-A002':'丹溪轉胞組，另一妊娠七八月婦',
'067-B87-W0143-A003':'遂令一老婦為上一患者協助者，不另生病例',
'067-B87-W0356-A004':'丹溪舊案，非薛',
'067-B87-W0356-A006':'丹溪舊案，非薛',
'067-B87-W0356-A007':'同丹溪組，另婦蟲患',
'067-B87-W0455-A001':'錢仲陽明署',
'067-B87-W0455-A002':'陳斗嵓明署',
'067-B87-W0455-A003':'程仁甫明署',
'067-B87-W1158-A001':'龐安常明署',
'067-B87-W1158-A002':'生一男為上患者產子結果，不另立病例；龐安常',
'067-B87-W1158-A003':'晚本龐曰；濟陰綱目24同；另卷本事方亦載類似病情，非薛',
'067-B87-W1158-A004':'吳茭山明署',
'069-B87-W0998-A003':'滑伯仁明署',
'070-B87-W0001-A004':'汪氏明署',
'070-B87-W1197-A001':'丹溪明署',
'070-B87-W1197-A002':'同丹溪組，另一婦',
}
# exact original B87 spans verified against physical lines
out=[]
for k,(st,note,splits,bs,late_range) in notes.items():
 id=key(k);r=R[id];p=P[id];s=p['source_text'];b=blk(*late_range);assert s in b['raw']
 seg=[];starts=[0]
 for marker,role in splits:
  off=s.index(marker);starts.append(off)
 starts.append(len(s))
 for i in range(len(starts)-1):
  raw=s[starts[i]:starts[i+1]]
  seg.append(dict(ordinal=i+1,span=[starts[i],starts[i+1]],raw=raw,role='first/source span' if not i else splits[i-1][1]))
 out.append(dict(anchor_id=id,review_status=st,reason=note,provisional_source_text=s,subspans=seg,late_original=b,early_originals=[blk(*x,old=True) for x in bs],secondary=S.get(id,{}).get('matches',[])[:1]))
for k,(st,note,v,a,b) in family.items():
 id=key(k);r=R[id];out.append(dict(anchor_id=id,review_status=st,reason=note,late_original=r['late'],early_originals=[blk(v,a,b,True)]))
for k,note in others.items():
 id=key(k);r=R[id];out.append(dict(anchor_id=id,review_status='OTHER_DOCTOR_OR_NONPATIENT' if '同丹溪組' not in note else 'AUTHOR_CONTEXT',reason=note,late_original=r['late'],secondary=S.get(id,{}).get('matches',[])[:1]))
# Four source anchors truncated by the mainline window or inside an inline note; read exact subsequent physical lines.
from lxml import html
def electronic(path,book,needle):
 b=Path(path).read_bytes(); root=html.fromstring(b).xpath('//main')[0]; e=next(e for e in root if needle in e.text_content())
 return dict(book=book,source_url='https://jicheng.tw/tcm/book/'+book+'/index.html',html_line=e.sourceline,text=e.text_content(),source_sha256=hashlib.sha256(b).hexdigest())
four=[
 ('061-B87-W0633-A001',(61,689,694),'EARLY_PARALLEL','原錨點只留一婦人患，續讀完整病程、半載而痊；婦人良方31卷289–292回接。',[(31,289,292)],[]),
 ('068-B87-W0468-A001',(68,487,488),'UNRESOLVED_VOICE','括注內完整患者而非正文下一節薛；產鑑、古今醫案按平行均無明署，保留匿名。',[],[electronic('follow-b05/chanjian.html','產鑑','日食茶粥'),electronic('an.html','古今醫案按','日食茶粥')]),
 ('111-B87-W0817-A003',(111,873,876),'NAMED_SOURCE_RECOVERED','原錨只留下年三十脈如屋漏雀啄；外科樞要15卷48–51具名南濠沈克章子，晚本文字色夭,早本原字七天（疑字待圖），電子原本色赤。不可作新患者。',[(15,48,51)],[electronic('sy.html','外科樞要','南濠沈克章子')]),
 ('112-B87-W0250-A005',(112,306,308),'MULTIPLE_EARLY_SOURCES','錨點漏完整病程；汪機外科理例及外科心法的男子貼骨癰同文，心法把一媼與此男子共用治療句，勿混一人或併作外科發揮另一具名性別婦人。',[],[electronic('ll.html','外科理例','一人患貼骨疽。腿細短軟'),electronic('xf.html','外科心法','一男子，患貼骨癰，腿細短軟')])
]
for k,rng,st,note,bs,elec in four:
 id=key(k);out.append(dict(anchor_id=id,review_status=st,reason=note,late_original=blk(*rng),early_originals=[blk(*x,old=True) for x in bs],secondary_full_paragraphs=elec))
assert len({r['anchor_id'] for r in out})==len(out)
for i in range(0,len(out),20):
 (O/f'MANUAL_REVIEW_{i//20+1:02d}.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out[i:i+20]))
# Keep all 562 identifiers and exact source evidence (best candidate). Raw source text of provisional spans independently verified.
records=[]
for id,r in R.items():
 d=dict(anchor_id=id,source_status=r['status'],provisional=id in P,query=r.get('query'),late=r.get('late'),early=r.get('early',[])[:1])
 if id in P:
  x=P[id];v=A[id]['volume'];a=x['source']['first_line'];b=x['source']['last_line'];assert x['source_text'] in blk(v,a,b)['raw'];d['original_B87_span']=x['source_text'];d['original_B87_attribution_status']=x['attribution_status']
 if id in S:
  sec=S[id]['matches'][:1]
  for m in sec:
   m['source_url']='https://jicheng.tw/tcm/book/'+m['book']+'/index.html'
  d['secondary']=sec
 
 if id in {key(q[0]) for q in four}:
  f=next(q for q in four if key(q[0])==id);d['manual_original_source']=blk(*f[1]);d['manual_source_status']='RESOLVED_WINDOW_LIMIT_OR_INLINE_ANNOTATION'
 records.append(d)
# Split into manageable files, retain original order and every ID.
for i in range(0,len(records),35):
 (O/f'BRIDGE_{i//35+1:02d}.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records[i:i+35]))
stats=dict(anchors=len(records),provisional=len(P),provisional_exact_source_replay=len(P),primary_status=dict(collections.Counter(r['status'] for r in R.values())),primary_provisional_status=dict(collections.Counter(r['status'] for r in R.values() if r.get('provisional'))),secondary_checked=len(S),secondary_strong=sum(bool(r['matches']) and r['matches'][0]['cov']>=.8 and r['matches'][0]['density']>=.75 for r in S.values()),secondary_provisional_strong=sum(r['provisional'] and bool(r['matches']) and r['matches'][0]['cov']>=.8 and r['matches'][0]['density']>=.75 for r in S.values()),manual_review=len(out),four_machine_anchors_resolved_manually=4,manual_review_types=dict(collections.Counter(r['review_status'] for r in out)))
(O/'STATS.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n');print(stats)
