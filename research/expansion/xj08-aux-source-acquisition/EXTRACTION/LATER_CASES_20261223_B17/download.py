import urllib.request,zipfile,io,concurrent.futures,pathlib,json,hashlib
p=pathlib.Path('follow-b37')
books={'KR4e0131': '家藏集（吳寬）', 'KR4e0132': '歸田稿（謝遷）', 'KR4e0138': '容春堂集（邵寶）', 'KR4e0147': '懷星堂集（祝允明）', 'KR4e0149': '東江家藏集（顧清）', 'KR4e0152': '顧華玉集（顧璘）', 'KR4e0153': '華泉集（邊貢）', 'KR4e0155': '清惠集（劉麟）', 'KR4e0164': '莊渠遺書（魏校）', 'KR4e0165': '儼山集（陸深）', 'KR4e0173': '文簡集（孫承恩）', 'KR4e0175': '考功集（薛蕙）', 'KR4e0176': '雲村集（許相卿）', 'KR4e0186': '陸子餘集（陸粲）', 'KR4e0188': '皇甫司勳集（皇甫汸）', 'KR4e0190': '荊川集（唐順之）', 'KR4e0191': '皇甫少玄集（皇甫涍）', 'KR4e0194': '張莊僖文集（張永明）', 'KR4e0196': '具茨詩集（王立道）', 'KR4e0212': '鯤溟詩集（郭諫臣）'}
def get(x):
 rid,name=x
 req=lambda u:urllib.request.Request(u,headers={'User-Agent':'XueJi corpus historical source research'})
 try:
  d=json.load(urllib.request.urlopen(req('https://api.github.com/repos/kanripo/'+rid),timeout=30))
  branch=d['default_branch']
  sha=json.load(urllib.request.urlopen(req('https://api.github.com/repos/kanripo/'+rid+'/commits/'+branch),timeout=30))['sha']
  url=f'https://codeload.github.com/kanripo/{rid}/zip/{sha}'
  b=urllib.request.urlopen(req(url),timeout=90).read()
  z=zipfile.ZipFile(io.BytesIO(b));names=[n for n in z.namelist() if n.endswith('.txt')]
  out=p/rid;out.mkdir(exist_ok=True)
  for n in names: (out/pathlib.Path(n).name).write_bytes(z.read(n))
  return {'id':rid,'book':name,'branch':branch,'sha':sha,'zip_sha256':hashlib.sha256(b).hexdigest(),'zip_bytes':len(b),'url':url,'text_files':len(names)}
 except Exception as e:return {'id':rid,'book':name,'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(6) as ex:
 records=list(ex.map(get,books.items()))
(p/'sources.json').write_text(json.dumps(records,ensure_ascii=False,indent=2))
print(json.dumps(records,ensure_ascii=False,indent=2))
