import pathlib,json,hashlib,zipfile
D=pathlib.Path(__file__).resolve().parent
n=0
for f in sorted(D.glob('PASSAGES_*.jsonl')):
 for line in f.read_text().splitlines():
  r=json.loads(line);s=r['span'];assert r['source']['source_paragraph'][s['start']:s['end_exclusive']]==s['text'];n+=1
print(n,'spans exact')
with zipfile.ZipFile('follow-b04/xue-wyg.zip') as z:
 for r in map(json.loads,(D/'FIXED_WYG_BLOCKS.jsonl').read_text().splitlines()):
  name=next(x for x in z.namelist() if x.endswith(f"_{r['volume']:03}.txt"))
  b=z.read(name);assert hashlib.sha256(b).hexdigest()==r['source_file_sha256'];assert '\n'.join(b.decode().splitlines()[r['first_line']-1:r['last_line']])==r['raw']
print('16 WYG blocks exact')
