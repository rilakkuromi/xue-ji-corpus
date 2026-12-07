const $ = id => document.getElementById(id);
const {version, cases} = JSON.parse($('case-data').textContent);
const images = JSON.parse($('image-data').textContent);
const storageKey = version.batch;
const esc = value => String(value ?? '').replace(/[&<>"']/g, char =>
  ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'})[char]);
const blank = () => Object.fromEntries(cases.map(c => [c.id, {decision:'', comment:''}]));
let state = blank();
let storageAvailable = false;

function validate(obj, allowDraft = false) {
  if (!obj || Object.entries(version).some(([k,v]) => obj[k] !== v) ||
      !Array.isArray(obj.records) || obj.records.length !== cases.length) {
    throw Error('审核文件与本批案号或版本不匹配。');
  }
  const rows = new Map(obj.records.map(r => [r?.case_id,r]));
  const result = blank();
  for (const c of cases) {
    const r = rows.get(c.id);
    if (!r || r.source_blob !== c.sha || !['pass','fail','unreviewed'].includes(r.decision) ||
        typeof r.comment !== 'string' || (!allowDraft && r.decision === 'fail' && !r.comment.trim())) {
      throw Error('案号、正文版本或审核意见有误：' + c.id);
    }
    result[c.id] = {decision:r.decision === 'unreviewed' ? '' : r.decision, comment:r.comment};
  }
  return result;
}

const valid = r => r.decision === 'pass' || (r.decision === 'fail' && Boolean(r.comment.trim()));
function snapshot() {
  return {...version, complete:cases.every(c => valid(state[c.id])), records:cases.map(c => ({
    case_id:c.id, source_blob:c.sha, decision:state[c.id].decision || 'unreviewed', comment:state[c.id].comment,
  }))};
}

function storageLabel() {
  $('storage-status').textContent = storageAvailable
    ? '此浏览器会自动保存。换设备或移动文件前，请先导出 JSON。'
    : '此浏览器无法自动保存。请在关闭前导出 JSON。';
}
function save() {
  if (!storageAvailable) return;
  try {localStorage.setItem(storageKey, JSON.stringify(snapshot()));}
  catch {storageAvailable = false; storageLabel();}
}
try {
  const prior = localStorage.getItem(storageKey);
  if (prior) state = validate(JSON.parse(prior), true);
  localStorage.setItem(storageKey, JSON.stringify(snapshot()));
  storageAvailable = true;
} catch {}
storageLabel();

function scanView(s,c) {
  return `<figure data-path="${esc(s.path)}" data-order="${s.order}" data-page="${s.page}">
    <figcaption><b>${esc(s.label)}${c.scans.length > 1 ? `（${s.order}/${c.scans.length}）` : ''}</b></figcaption>
    <button class="scan-trigger" type="button" aria-label="放大${esc(s.label)}"><img class="scan-image"
      width="${s.width}" height="${s.height}" src="${images[s.path]}" loading="lazy" alt="${esc(c.book)} · ${esc(s.label)}"></button>
    <figcaption>${esc(s.attribution)}</figcaption></figure>`;
}

function render(c,i) {
  return `<article id="case${i+1}" data-id="${esc(c.id)}">
    <h2>《${esc(c.book)}》</h2><p class="small case-id">${esc(c.id)}</p>
    <section class="scanpane"><h3>原始书影</h3><p class="small">${esc(c.loc)}</p>${c.scans.map(s => scanView(s,c)).join('')}</section>
    <section class="textpane"><h3>校订后的简体正文</h3><div class="original">${esc(c.body)}</div></section>
    <section class="textpane"><h3>白话译解</h3><div class="translation">${esc(c.translation)}</div></section>
    <fieldset><legend>专家审核结论</legend>
      <div class="decision"><label><input type="radio" name="${esc(c.id)}" value="pass">通过</label>
      <label><input type="radio" name="${esc(c.id)}" value="fail">不通过</label></div>
      <label class="note-label" for="note${i+1}">修改意见或存疑点</label>
      <textarea id="note${i+1}" aria-describedby="error${i+1}"></textarea>
      <p id="error${i+1}" class="invalid" hidden>请填写修改意见或说明存疑点。</p>
    </fieldset>
  </article>`;
}

$('cases').innerHTML = cases.map(render).join('');
$('nav').innerHTML = cases.map((c,i) => `<a id="nav${i+1}" href="#case${i+1}" title="${esc(c.id)}">${esc(c.book)} · ${esc(c.id.split('-').slice(4).join('-'))}</a>`).join('');

function refreshCase(c,i) {
  const article = $('case'+(i+1)), r = state[c.id], note = $('note'+(i+1));
  for (const radio of article.querySelectorAll('input[type=radio]')) radio.checked = radio.value === r.decision;
  if (note.value !== r.comment) note.value = r.comment;
  const required = r.decision === 'fail';
  note.required = required;
  const missing = required && !r.comment.trim();
  note.setAttribute('aria-invalid', String(missing));
  article.querySelector('.note-label').textContent = '修改意见或存疑点' + (required ? '（必填）' : '（选填）');
  $('error'+(i+1)).hidden = !missing;
  $('nav'+(i+1)).className = valid(r) ? (r.decision === 'pass' ? 'done' : 'fail') : '';
}
function refreshProgress() {
  $('progress').textContent = `已审核 ${cases.filter(c => valid(state[c.id])).length} / ${cases.length} 案`;
}
function restore() { cases.forEach(refreshCase); refreshProgress(); }
restore();
cases.forEach((c,i) => {
  const article = $('case'+(i+1));
  function update() {save(); refreshCase(c,i); refreshProgress();}
  article.querySelectorAll('input[type=radio]').forEach(radio => radio.addEventListener('change', () => {
    state[c.id].decision = radio.value;
    update();
  }));
  $('note'+(i+1)).addEventListener('input', e => {state[c.id].comment = e.target.value; update();});
});

function message(text,error=false) {
  $('message').textContent = text;
  $('message').className = error ? 'invalid' : '';
}
$('export').onclick = () => {
  const i = cases.findIndex(c => state[c.id].decision === 'fail' && !state[c.id].comment.trim());
  if (i >= 0) {
    message('请先填写「不通过」医案的修改意见或存疑点。',true);
    $('note'+(i+1)).focus();
    return;
  }
  const data = {...snapshot(), exported_at:new Date().toISOString()};
  const url = URL.createObjectURL(new Blob([JSON.stringify(data,null,2)+'\n'],{type:'application/json;charset=utf-8'}));
  const a = document.createElement('a');
  a.href = url;
  a.download = `薛己医案_第二批10案审核结果_${data.complete ? '已完成' : '部分进度'}.json`;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url),5000);
  message('已发起 JSON 下载。');
};
$('import').onclick = () => $('file-import').click();
$('file-import').onchange = async e => {
  const file = e.target.files[0];
  if (!file) return;
  try {
    const next = validate(JSON.parse(await file.text()));
    if (Object.values(state).some(r => r.decision || r.comment) &&
        !confirm('导入会替换当前审核进度，是否继续？')) return;
    state = next;
    save();
    restore();
    message('导入成功，已恢复审核结论和备注。');
  } catch (err) {
    message('导入失败。' + (err instanceof SyntaxError ? '请选择有效的 JSON 审核文件。' : err.message),true);
  } finally {e.target.value = '';}
};
