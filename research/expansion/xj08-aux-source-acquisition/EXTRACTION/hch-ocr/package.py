import re,json,pathlib,statistics,sys,hashlib
B=pathlib.Path('rapid_bulk')
D=pathlib.Path('rapid_deliver');D.mkdir(exist_ok=True)
N=int(sys.argv[1])
pages=[]
# Types are a routing scheme, not proof from lexical recognition.
voice=[
 ('xue_explicit_cue',r'(?:薛(?:己|立[齋斋])曰|立[齋斋]曰|立[齋斋]先生曰|薛[氏]曰)'),
 ('huang_editor_explicit_cue',r'(?:[黃黄](?:承昊|履素)(?:按|曰|云)|[黃黄]按|履素(?:按|曰))'),
 ('third_party_explicit_cue',r'(?:王[節节][齋斋](?:方|曰|云)|大雅云|[東东]坡先生|[張张]先生云|先生云)'),
 ('theory_or_ambiguous_cue',r'(?:醫[論论]|附[論论]嶺南諸病|凡例|愚按|先生曰|[陰阴][陽阳][氣气]血)'),
 ('first_person_patient_candidate',r'(?:余[謂谓]|予[謂谓]|余(?:[診诊]|治)|予(?:[診诊]|治)|余之目[擊击])')
]
names=re.compile(r'(?:一(?:男子|婦人|妇人|女子|老人|老婦|老妪|老嫗|婦|妇|儒者|童子|小兒|小儿|兒|女|人|產婦|产妇)|家母|家父)')
CJK=r'[\u3400-\u9fff]'
for i in range(1,N+1):
 d=json.loads((B/f'{i:03}.json').read_text()); assert d['pdf_page']==i and [x['side'] for x in d['halves']]==['R','L']; pages.append(d)
assert len(pages)==N
for off in range(0,N,25):
 batch=pages[off:off+25]; assert len(batch)==25
 (D/f'HCH_OCR_{off+1:03}-{off+25:03}.jsonl').write_text(''.join(json.dumps(z,ensure_ascii=False,separators=(',',':'))+'\n' for z in batch))
clues=[];candidates=[];page_map=[]
for p in pages:
 no=p['pdf_page']
 if no in range(1,59): volume=1
 elif no in range(59,95):volume=2
 elif no in range(95,140):volume=3
 elif no in range(140,185):volume=4
 elif no in range(185,246):volume=5
 else: volume=6
 page_map.append({'pdf_page':no,'key':f'HCH-{no:03}','physical_book_from_a02':volume,'region_batch':f'HCH_OCR_{((no-1)//25)*25+1:03}-{((no-1)//25+1)*25:03}.jsonl','ocr_halves':['R','L'],'ocr_no_cjk':[s['side'] for s in p['halves'] if not s['machine_cjk_glyphs']],'tall_frame_possible_cover':p['tall_frame_possible_cover'],'visual_status':('appendix_visual_transcribed' if 291<=no<=297 else 'appendix_nonbody_visual' if no>=298 else 'some_visual_anchors_only' if no in (4,5,6,7,10,11,12,80,81,82,220) else 'machine_only')})
 if no<10 or no>=291:continue
 for s in p['halves']:
  cs=s['columns_and_fragments']; t=''.join(z['text_ocr'] for z in cs); offsets=[];o=0
  for z in cs: offsets.append((o,o+len(z['text_ocr']),z));o+=len(z['text_ocr'])
  for typ,rx in voice:
   for m in re.finditer(rx,t):
    col=next((z['col_group'] for b,e,z in offsets if b<=m.start()<e),None)
    clues.append({'page':no,'half':s['side'],'machine_col_group':col,'cue':m[0],'hint_type':typ,'is_final_attribution':False})
  for m in names.finditer(t):
   if no in [80,81,82,220]:continue   # separately selected visual windows, not a whole-book dedup
   if m.start()>0 and (t[m.start()-1] in '第十七八九一二三四五六' and m[0] in ['一人','一女']):continue
   ctx=t[m.start():m.end()+125]
   if not re.search(r'(?:患|病|疾|[脈脉]|發熱|发热|腹痛|不食)',ctx):continue
   if not re.search(r'(?:用|[診诊]|[謂谓]|[藥药]|服|而[癒愈]|遂愈|不應|不应|乃)',ctx):continue
   col=next((z['col_group'] for b,e,z in offsets if b<=m.start()<e),None)
   prev=t[max(0,m.start()-35):m.start()]
   hints=[{'type':k,'cue':a.group()} for k,r in voice for a in re.finditer(r,prev)]
   candidates.append({'id':f"HCH-RAPID-{no:03}{s['side']}-{m.start():03}",'page':no,'half':s['side'],'machine_col_group':col,'start_ocr_char':m.start(),'cue_as_recognized':m[0],'excerpt_raw_ocr':ctx,'possible_local_voice_hints':hints,'asset_url':p['asset_url'],'status':'machine_proposed_not_visually_verified','clinician_attribution':'unresolved','canon_overlap':'not_compared','included_in_xue_case_count':False})
for k,rows in [('HCH_OCR_CASE_REVIEW_QUEUE.jsonl',candidates),('HCH_OCR_LAYER_CUES.jsonl',clues),('HCH_PAGE_MAP.jsonl',page_map)]:
 (D/k).write_text(''.join(json.dumps(z,ensure_ascii=False,separators=(',',':'))+'\n' for z in rows))
halves=[s for p in pages for s in p['halves']]
scores=[c['model_conf'] for s in halves for c in s['columns_and_fragments'] if not c['short_fragment']]
stats={'page_count':len(pages),'half_count':len(halves),'zero_recognized_cjk_half_count':sum(1 for s in halves if not s['machine_cjk_glyphs']),'total_recognized_CJK_glyphs_not_source_count':sum(s['machine_cjk_glyphs'] for s in halves),'median_ocr_model_conf_of_longer_fragments_not_exactness':statistics.median(scores) if scores else None,'case_review_queue_items_not_patient_counts':len(candidates),'speaker_theory_cue_items_not_attributions':len(clues),'engine':'rapidocr_onnxruntime 1.4.4 / bundled ch PP-OCRv4 det+rec; first pass, non-diplomatic','downloaded_book_in_this_run':False,'sha256':{z.name:hashlib.sha256(z.read_bytes()).hexdigest() for z in sorted(D.glob('*.jsonl'))}}
(D/'HCH_OCR_MACHINE_MANIFEST.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in stats.items() if k!='sha256'},ensure_ascii=False))
