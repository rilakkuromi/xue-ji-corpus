"""Fetch candidate image witnesses to a temporary directory, verify provider SHA1.
No binary or image redistribution, no uploads. Output metadata only."""
import hashlib,json,tempfile,urllib.request,urllib.parse,concurrent.futures
from pathlib import Path
SOURCES=[["06040570","5/50","CADAL06040570_薛氏醫案·卷二十六.djvu","7cf7e34e97a5fc6509fcdae968264004b7503375",108],["06040571","a/aa","CADAL06040571_薛氏醫案·卷二十七.djvu","5773c9cb554c94d75981353c8479d8f3bd643d1a",140],["06040572","9/95","CADAL06040572_薛氏醫案·卷二十八~卷二十九.djvu","e91a613743ea7e0424ac49b1dd94cd1dd0e1b750",141],["06040573","d/de","CADAL06040573_薛氏醫案·卷三十~卷三十一.djvu","b57d7c77479a08663ba15953d53665b49ff77cdf",215]]
def fetch(row):
    sid,sub,name,expected,pages=row
    url='https://upload.wikimedia.org/wikipedia/commons/'+sub+'/'+urllib.parse.quote(name,safe='~')
    result={'id':sid,'url':url,'expected_sha1':expected,'catalog_pages':pages,'image_reviewed':False}
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'XJ04 historical-text research QA/1.0 (read-only file verification)'})
        with urllib.request.urlopen(req,timeout=35) as response:
            data=response.read(32*1024*1024+1)
        result.update(bytes=len(data),sha1=hashlib.sha1(data).hexdigest(),sha256=hashlib.sha256(data).hexdigest(),djvu_signature=data[:12].hex())
        result['verified']=result['sha1']==expected and data.startswith(b'AT&TFORM')
    except Exception as e: result.update(verified=False,error=str(e))
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    results=list(pool.map(fetch,SOURCES))
for result in results: print(json.dumps(result,ensure_ascii=False))
assert all(x['verified'] for x in results), 'One or more original scan objects unavailable or SHA1 mismatch'
print('PASS: original scan file byte checks only; no page mapping or case image review')
