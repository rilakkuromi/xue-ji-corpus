import urllib.request,concurrent.futures,pathlib
from urllib.parse import quote
books={'fjsj':'馮氏錦囊秘錄','ys':'醫述','yxczl':'醫學從眾錄','yxzc':'醫學真傳','yxjc':'醫學集成','wsfk':'萬氏婦科','gjyc':'古今醫徹','yfj':'醫方集解','yj':'醫級','lzzy':'臨證指南醫案','cjl':'慈幼新書','fkjl':'婦科經綸','yka':'幼科類萃','yzws':'醫宗金鑑','jbyl':'證治百問','yzz':'醫學正傳','yq':'醫權','ycc':'醫醇賸義'}
def get(kv):
 k,t=kv;u='https://jicheng.tw/tcm/book/'+quote(t)+'/index.html'
 try:
  with urllib.request.urlopen(u,timeout=30) as r:b=r.read(); print(k,t,r.status,len(b),flush=True)
  pathlib.Path('follow-b30',k+'.html').write_bytes(b)
 except Exception as e:print(k,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(get,books.items()))
