from pathlib import Path
from hashlib import sha256
import json
from html.parser import HTMLParser
p=Path(__file__).parent
m=json.loads((p/'MANIFEST.json').read_text())
def check(f):
 b=(p/f['file']).read_bytes()
 assert len(b)==f['bytes'] and sha256(b).hexdigest()==f['sha256'],f['file']
 return b
lines={}
for f in m['fixed_html_slices']:
 b=check(f);ls=b.decode().splitlines()
 assert len(ls)==f['physical_last_line']-f['physical_first_line']+1
 lines.update(zip(range(f['physical_first_line'],f['physical_last_line']+1),ls))
class Text(HTMLParser):
 def __init__(self):super().__init__();self.parts=[]
 def handle_data(self,d):self.parts.append(d)
ids=set();count=0
for f in m['files']:
 rows=[json.loads(s) for s in check(f).decode().splitlines()]
 assert len(rows)==f['rows']
 if not f['file'].startswith('JYQS'):continue
 for r in rows:
  assert r['source_record_id'] not in ids
  ids.add(r['source_record_id'])
  line=lines[r['physical_html_line']]
  assert sha256(line.encode()).hexdigest()==r['raw_html_line_sha256']
  parser=Text();parser.feed(line)
  assert ''.join(parser.parts)==r['passage'],r['source_record_id']
  count+=1
print(f'{count} unique selected paragraphs exactly replayed from archived original HTML lines')
