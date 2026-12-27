# Reproducible DOM scan (public text only; no credentials)
import urllib.request, urllib.parse, re, html, hashlib
u="https://jicheng.tw/tcm/book/"+urllib.parse.quote("產鑑")+"/index.html"
b=urllib.request.urlopen(u,timeout=30).read()
print("bytes",len(b),"sha256",hashlib.sha256(b).hexdigest())
p=[html.unescape(re.sub("<[^>]+>","",x)).strip() for x in re.findall(r'<div data-sec="p">(.*?)</div>',b.decode(),re.S)]
print("paragraphs",len(p))
for i,x in enumerate(p,1):
    if re.search("薛|立齋|新甫|一婦|一產|一妊|一姙|余治|予治|嘗治|曾治|一人|一女|史萬湖|賈氏婦",x):
        print(i,x)
# The output is a candidate queue, not a patient count or proof of attribution.
