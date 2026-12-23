from pathlib import Path
import re,json,hashlib
p=Path('follow-b37')
names=r'薛[己已巳鎧鍇]|薛新[甫父]|薛立[齋斎]|薛院[使判]|[醫医]薛|薛[太泰]醫|薛良武|薛氏.{0,5}(?:醫|治)|薛君|薛生|薛翁|薛公'
R=[]; stats={}
for d in sorted(p.glob('KR4*')):
 if not d.is_dir():continue
 stats[d.name]={'files':0,'chars':0,'exact':0,'broad':0}
 for f in sorted(d.glob('*.txt')):
  ls=f.read_text().splitlines();chars='';line=[]
  for i,l in enumerate(ls,1):
   if l.startswith(('#','<pb:')):continue
   x=re.sub(r'[\s¶]','',l);chars+=x;line += [i]*len(x)
  stats[d.name]['files']+=1;stats[d.name]['chars']+=len(chars)
  for m in re.finditer(names,chars):
   a=max(0,m.start()-160);b=min(len(chars),m.end()+160);text=chars[a:b]
   broad=m.group() in ['薛君','薛生','薛翁','薛公'] or ('薛氏' in m.group())
   if broad and not re.search('醫|疾|病|藥|脉|脈|疽|診|痘|瘡',text):continue
   stats[d.name]['broad' if broad else 'exact']+=1
   R.append({'repo':d.name,'file':f.name,'line':line[m.start()],'match':m.group(),'context':text,'start_line':line[a],'end_line':line[b-1],'broad':broad,'file_sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
(p/'screen.jsonl').write_text(''.join(json.dumps(d,ensure_ascii=False)+'\n' for d in R))
(p/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2))
print(json.dumps(stats,ensure_ascii=False,indent=2));print(len(R))
for x in R: print(x['repo'],x['file'],x['line'],x['match'],x['context'])
