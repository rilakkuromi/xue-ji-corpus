import json,re,unicodedata,collections,hashlib
from pathlib import Path
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--wyg-dir', default='follow-b11/source_map/wyg')
parser.add_argument('--hch-file', default='myla-extra/HCH.jsonl')
parser.add_argument('--output', default='follow-b11/source_map/CANDIDATE_LINKS.jsonl')
args=parser.parse_args()
D=Path(args.wyg_dir)
# Explicit orthographic equivalences only for searching; raw source remains unchanged.
trans=str.maketrans({'黄':'黃','茋':'芪','栢':'柏','查':'楂','内':'內','隂':'陰','𠻳':'嗽','㵼':'瀉','㵯':'瀉','却':'卻','脉':'脈','髙':'高','无':'無','曽':'曾','减':'減','巳':'已','强':'強','羙':'美','囘':'回','㑹':'會','渇':'渴','葢':'蓋','闗':'關','殁':'歿','症':'證','濇':'澀','澁':'澀','术':'術','滚':'滾','殻':'殼','庵':'菴','虚':'虛','温':'溫','着':'著','歳':'歲','黒':'黑','麯':'麴','礙':'碍','𨚫':'卻'})
def norm(s):
 return ''.join(c for c in unicodedata.normalize('NFKC',s).translate(trans) if '\u3400'<=c<='\u9fff' or 0x20000<=ord(c)<=0x2fa1f)
sources={}; inv=collections.defaultdict(list)
K=12
for p in sorted(D.glob('*.txt')):
 lines=p.read_text().splitlines(); text=''; pos=[]
 for j,l in enumerate(lines,1):
  if not l or l.startswith(('#','<pb:')):continue
  n=norm(l);text+=n;pos.extend([j]*len(n))
 sources[p.stem]=(lines,text,pos,hashlib.sha256(p.read_bytes()).hexdigest())
 for i in range(len(text)-K+1):
  inv[text[i:i+K]].append((p.stem,i))
rows=[]
for r in map(json.loads,open(args.hch_file)):
 if not r.get('passage'):continue
 s=norm(r['passage'])
 if len(s)<K:continue
 # Group by nearby alignment; allow <= 48 chars of omitted/added context.
 score={}
 for i in range(len(s)-K+1):
  matches=inv.get(s[i:i+K],[])
  if len(matches)>10:continue
  for vol,j in matches:
   key=(vol,round((j-i)/48))
   score.setdefault(key,[]).append((i,j))
 hits=[]
 for (vol,bin),m in score.items():
  if len(m)<3:continue
  # Expand to adjacent bins but keep offsets coherent.
  mm=sorted(set(m+score.get((vol,bin-1),[])+score.get((vol,bin+1),[])))
  covered=set(c for i,j in mm for c in range(i,i+K))
  spans=[(i,j) for i,j in mm]
  lo=min(j for i,j in mm);hi=max(j+K-1 for i,j in mm)
  lines,t,pos,h=sources[vol];a,b=pos[lo],pos[hi]
  hits.append((len(covered),vol,a,b,lo,hi,mm))
 if not hits: continue
 hits.sort(key=lambda h:h[0],reverse=True)
 top=hits[0]
 cnt,vol,a,b,lo,hi,mm=top
 # Collapse duplicate bins for same overlapping location; score margin to next distinct locus.
 second=next((h for h in hits[1:] if h[1]!=vol or h[2]>b+2 or h[3]<a-2),None)
 if cnt<24:continue
 lines,t,pos,h=sources[vol]
 coverage=cnt/len(s)
 # Preserve exact independent text excerpts, source lines and original oracle unchanged.
 anchors=[]
 for i,j in mm:
  if not anchors or i>=anchors[-1][0]+K:
   anchors.append([i,j,s[i:i+K]])
 row={"source_record_id":r["source_record_id"],"hch_location":r["location"],"frozen_source_ref":r["frozen_source_record"],"hch_role":r["speaker_or_clinician_as_recorded"],"hch_chars_norm":len(s),"matched_hch_chars_norm":cnt,"anchor_coverage":round(coverage,4),"distinct_source_margin":cnt-(second[0] if second else 0),"volume":vol,"line_start":a,"line_end":b,"source_url":f"https://github.com/kanripo/KR3e0070/blob/051f31b57f1d75235813ede19ab715293d124598/KR3e0070_{vol}.txt#L{a}-L{b}","source_line_window":"\n".join(lines[a-1:b]),"anchors":[{"hch_norm_offset":i,"wyg_norm_offset":j,"anchor":x} for i,j,x in anchors],"status":"strong_candidate" if coverage>=.65 and cnt>=48 and (not second or cnt-second[0]>=24) else "partial_or_ambiguous_candidate"}
 rows.append(row)
rows.sort(key=lambda r:(r["status"]!="strong_candidate",-r["anchor_coverage"],-r["matched_hch_chars_norm"]))
Path(args.output).write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows))
print(collections.Counter(r['status'] for r in rows))
print(collections.Counter((r['hch_role'],r['status']) for r in rows))
print('Volumes',collections.Counter(r['volume'] for r in rows))
for r in rows[:25]:print(r['source_record_id'],r['volume'],r['line_start'],r['line_end'],r['anchor_coverage'],r['hch_role'])
