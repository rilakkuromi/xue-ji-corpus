"""Read the public-domain originals independently; compare raw bytes with manifest."""
import urllib.request,json,pathlib,hashlib,subprocess
a=json.loads(pathlib.Path('assets.json').read_text())
for row in a:
    f=pathlib.Path(row['name'])
    if not f.exists():
        q=urllib.request.Request(row['url'],headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(q,timeout=180) as r: f.write_bytes(r.read())
    data=f.read_bytes()
    assert len(data)==row['bytes'] and hashlib.sha256(data).hexdigest()==row['sha256'],f
    print(f,row['pages'],len(data),row['sha256'])
# For DjVu use ddjvu -format=ppm -page=<n> -scale=100; PDF pdftoppm -f <n> -l <n>.
# See findings.jsonl for page IDs. Never combine adjacent circle-separated excerpts.
