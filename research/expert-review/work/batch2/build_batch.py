import base64, json, re
from pathlib import Path

root=Path('work')
batch=root/'batch2'
out=Path('lizhai_expert_review_batch2_10.html')
cases=json.loads((batch/'verified_data.json').read_text())
checkpoint=json.loads((batch/'verified_checkpoint.json').read_text())
old=(root/'old/lizhai_expert_review_24_preflight.html').read_text()
css=re.search(r'<style>(.*?)</style>',old,re.S)[1].split('@media print')[0]
zoom=old[old.index('<dialog id="zoom-dialog"'):old.index('</dialog>')+len('</dialog>')]
zoom_js=old[old.index("const dialog=$('zoom-dialog')"):old.index("$('release-banner').textContent")]
zoom_js=zoom_js[:zoom_js.index("$('cases').addEventListener('click'")] + """
$('cases').addEventListener('click',event => {
  const button = event.target.closest('.scan-trigger');
  if (button) openZoom(button.querySelector('img'));
});
"""
zoom_js=zoom_js.replace('let zoomWidth=0,scale=1','let zoomWidth=0')
zoom=zoom.replace('<dialog id="zoom-dialog">','<dialog id="zoom-dialog" aria-label="原始书影放大">')
css += """
main{max-width:980px}h1{line-height:1.25}header{padding:1.5rem max(1rem,calc((100% - 940px)/2))}
article h2{margin-bottom:.15rem}.case-id{margin-top:0}.textpane{margin-top:1.3rem}
.scan-trigger{display:block;width:100%;padding:0;background:white;border:1px solid var(--line);border-radius:4px;overflow:hidden;cursor:zoom-in}
.scanpane figcaption{margin:.45rem 0}.scanpane h3{margin:0}
fieldset{margin:1.4rem 0 0;border:1px solid var(--line);border-radius:8px;padding:12px 16px}
legend{font-size:1.12rem;font-weight:700;padding:0 .4rem}
.note-label{display:block;margin:.3rem 0}#message{min-height:25px}#progress{margin-right:auto}
.scan-trigger:focus-visible,button:focus-visible,a:focus-visible{outline:3px solid #a65b22;outline-offset:3px}
dialog[open]{display:flex;flex-direction:column}.zoom-scroll{flex:1;min-height:0;height:auto}
@media(max-width:530px){.toolbar{gap:5px}.toolbar button{font-size:.87rem;padding:7px}#progress{width:100%}.original{font-size:17px}}
"""
version=dict(batch='xueji-expert-pilot-batch2-10-v1',schema_version=1,
             scan_commit=checkpoint['versions']['scans'],translation_commit=checkpoint['versions']['translation'],
             simplified_commit=checkpoint['versions']['simplified'])
keep=['id','book','loc','body','translation','sha','scans']
data=dict(version=version,cases=[{k:c[k] for k in keep} for c in cases])
images={i['path']:'data:image/jpeg;base64,'+base64.b64encode((root/'pinned'/i['sha256']).read_bytes()).decode()
        for i in checkpoint['verified_images']}
def embedded(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
html=f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>薛立斋医案专家审核 · 第二批 10 案</title><style>{css}</style></head>
<body><header><h1>薛立斋医案专家审核</h1><p>第二批 10 案 · 10 张整页书影 · 离线试审</p></header>
<main><section class="panel" aria-label="审核说明">
<p>请依次核对书影、简体正文和白话译解，再给出每案的总体结论。点击书影可放大。</p>
<p>允许分次审核。离开前请导出 JSON，之后可用同一份 HTML 导入继续。审阅结束后，将 JSON 通过微信或邮件回传即可。</p>
<p id="storage-status" class="small"></p><nav id="nav" aria-label="案号导航"></nav></section>
<div class="toolbar"><b id="progress" aria-live="polite"></b>
<button id="export" type="button">导出审核结果</button><button id="import" type="button" class="secondary">导入审核结果</button>
<input id="file-import" type="file" accept=".json,application/json" hidden></div>
<div id="message" role="status" aria-live="polite"></div><div id="cases"></div>
<footer class="panel">固定版本｜24 案名单及白话译解 <code>921cf292</code> · 简体正文 <code>668cdc7e</code> · 书影索引及整页图像 <code>7fa20ae6</code></footer></main>
{zoom}
<script id="case-data" type="application/json">{embedded(data)}</script>
<script id="image-data" type="application/json">{embedded(images)}</script>
<script>{(batch/'review.js').read_text()}{zoom_js}</script>
<noscript>请用启用 JavaScript 的浏览器打开此文件。</noscript></body></html>
"""
temp=out.with_suffix('.tmp')
temp.write_text(html,encoding='utf-8')
temp.replace(out)
print(out,out.stat().st_size)
