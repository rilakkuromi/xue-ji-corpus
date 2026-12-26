import json,re,glob,collections
from pathlib import Path
from lxml import html
def load(gl):return [json.loads(l) for f in glob.glob(gl) for l in open(f) if l.strip()]
def nor(s):return re.sub(r'[\s\u200b]+','',s)
prior=[*load('prior_full.jsonl'),*load('prior_women_child1.jsonl'),*load('prior34.jsonl'),*load('prior34_women_child1.jsonl')]
idx={(x['vol'],nor(x['text'])):x for x in prior}
allsets=[('B01',load('../xj08-aux-later-20261226-B02/handoff/GJTS-WOMEN*.jsonl')),('B02',load('../xj08-gjts-child-b02/handoff/CASES*.jsonl')),('B03',load('records.jsonl'))]
out=[];new=[];counts={};cache={}
for batch,rs in allsets:
 c=collections.Counter()
 for x in rs:
  n=x['volume']; k=x['html_dom_index']
  if batch=='B01':
   if n not in cache:
    t=html.parse(f'../xj08-aux-later-20261226-B02/GJTS-{n}.html');cache[n]=t.xpath('//div[contains(@class,"mw-parser-output")]')[0].xpath('.//h2|.//h3|.//h4|.//p')
   raw=cache[n][k].text_content()
  else:raw=x['raw_paragraph']
  r=idx.get((n,nor(raw)))
  if r:
   old={'batch':'B34' if 'id' in r else 'B16','old_id':r.get('id'),'old_file':r.get('prior_file','PREVIOUSLY_MISSED_28.jsonl'),'old_paragraph':r.get('paragraph',r.get('p')),'source_pages':r.get('source_pages',r.get('scan_pages'))}
   status='prior_same_raw_text'
  else:old=None;status='not_found_exact_in_B16_B34'
  c[status]+=1
  out.append({'batch':batch,'source_record_id':x['source_record_id'],'volume':n,'dom_index':k,'source_url':x['source_url'],'status':status,'old_source':old})
  if batch=='B03' and not old:new.append(x)
 counts[batch]=dict(c)
print(counts);print('B03 unmatched IDs:',[x['source_record_id'] for x in new]);print('B01+02 unmatched:',[(x['batch'],x['source_record_id']) for x in out if x['batch']!='B03' and x['old_source'] is None])
Path('reconciliation.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in out))
Path('reconciliation_counts.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2))
Path('novel_records.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in new))
