// XJ-04 frozen batch03 reproducibility check. Node.js 20+, no dependencies.
// Run from any directory: node research/expansion/xj04-furen-liangfang/qa01/reproduce_batch03.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
function reproduce(batchTexts,core,expectedText,base){
 const parse=s=>s.trim().split("\n").map(JSON.parse),all=batchTexts.flatMap(parse),expected=parse(expectedText),rows=[...core.matchAll(/^### (XJ-[A-Z]+-C-\S+)\n\n```yaml\n([\s\S]*?)\n```\n\n([\s\S]*?)(?=\n#{2,5} |\n<!--|$(?![\s\S]))/gm)].map(m=>({id:m[1],body:m[3].trim()}));
 if(rows.length!==1532||rows.filter(x=>x.id.includes("NKCZ")).length!==185||all.length!==182)throw Error("roster");
 const norm=s=>s.replace(/&KR\d+;/g,"").replace(/[^\p{Script=Han}]/gu,"").replace(/[虛虚]/g,"虚").replace(/[內内]/g,"内").replace(/[遙遥]/g,"遥").replace(/[黃黄]/g,"黄").replace(/[脇脅]/g,"脅").replace(/[术朮術]/g,"術").replace(/[珎珍]/g,"珍").replace(/[濇澁澀]/g,"澀").replace(/[𠻳嗽]/gu,"嗽").replace(/[茋芪耆]/g,"芪").replace(/[宫宮]/g,"宮").replace(/[嵗歲]/g,"歲").replace(/[沈沉]/g,"沉").replace(/[涼凉]/g,"涼").replace(/[徃往]/g,"往").replace(/[呉吳]/g,"吳").replace(/[絶絕]/g,"絕").replace(/[騐驗]/g,"驗").replace(/[袪祛]/g,"祛").replace(/[逺遠]/g,"遠").replace(/[徤健]/g,"健").replace(/[殁歿]/g,"歿").replace(/[鬰鬱]/g,"鬱").replace(/[爲為]/g,"為").replace(/[渇渴]/g,"渴").replace(/[痩瘦]/g,"瘦").replace(/[盜盗]/g,"盜");
 function gram(t){let a=Array.from(t);return new Set(a.slice(0,-2).map((_,i)=>a.slice(i,i+3).join("")))}
 function windows(t){let a=Array.from(t);if(a.length<=40)return [{offset:0,g:gram(t)}];let o=[];for(let i=0;i+40<=a.length;i+=20)o.push(i);if(o.at(-1)!==a.length-40)o.push(a.length-40);return o.map(i=>({offset:i,g:gram(a.slice(i,i+40).join(""))}))}
 const idx=(id,body)=>{let t=norm(body);return{id,t,g:gram(t),w:windows(t)}};
 const ci=rows.map(x=>idx(x.id,x.body)),ei=all.map(x=>idx(x.candidate_id,x.working_text));if(new Set(ei.map(x=>x.id)).size!==ei.length)throw Error("IDs");
 const round=x=>Math.round(x*1000)/1000,inter=(a,b)=>{let n=0;for(let g of a)if(b.has(g))n++;return n};
 function rank(q,ix){let out=ix.filter(r=>r.id!==q.id).map(r=>{let n=inter(q.g,r.g),local=0;for(let a of q.w){let s=inter(a.g,r.g);local=Math.max(local,s/(a.g.size||1))}return {r,case_id:r.id,jaccard:round(n/(q.g.size+r.g.size-n||1)),containment:round(n/(Math.min(q.g.size,r.g.size)||1)),shared_trigrams:n,prelocal:local}});out.sort((a,b)=>b.jaccard-a.jaccard||b.shared_trigrams-a.shared_trigrams||a.case_id.localeCompare(b.case_id));let shortlist=new Map();for(let x of [...out.slice().sort((a,b)=>b.prelocal-a.prelocal||b.shared_trigrams-a.shared_trigrams).slice(0,12),...out.slice().sort((a,b)=>b.containment-a.containment||b.shared_trigrams-a.shared_trigrams).slice(0,12)])shortlist.set(x.case_id,x.r);
 let loc=[...shortlist.values()].map(r=>{let best={local_jaccard:0,shared_trigrams:0,query_normalized_char_offset:0,target_normalized_char_offset:0};for(let a of q.w)for(let b of r.w){let n=inter(a.g,b.g),sc=n/(a.g.size+b.g.size-n||1);if(sc>best.local_jaccard||sc===best.local_jaccard&&n>best.shared_trigrams)best={local_jaccard:sc,shared_trigrams:n,query_normalized_char_offset:a.offset,target_normalized_char_offset:b.offset}}return {case_id:r.id,...best,local_jaccard:round(best.local_jaccard)}}).sort((a,b)=>b.local_jaccard-a.local_jaccard||b.shared_trigrams-a.shared_trigrams).slice(0,5);
 return {global:out.map(({r,prelocal,...x})=>x),loc}}
 const em=new Map(expected.map(x=>[x.candidate_id,x])),errors=[],queue=[];let pass=0;for(let q of ei){let r=rank(q,ci),e=rank(q,ei);let out={candidate_id:q.id,core_commit:base,compared_cases:1532,compared_nkcz:185,compared_extension_records:ei.length-1,top_all:r.global.slice(0,5),top_nkcz:r.global.filter(x=>x.case_id.includes("NKCZ")).slice(0,3),top_extension:e.global.slice(0,5),local_core:r.loc,local_extension:e.loc,status:"candidate_only_no_event_merge"};let prior=em.get(q.id),fields=Object.keys(out).filter(k=>JSON.stringify(out[k])!==JSON.stringify(prior?.[k]));if(fields.length)errors.push({candidate_id:q.id,fields});else pass++;for(let [scope,k] of [["core",r],["extension",e]])if(k.global[0].jaccard<.30&&k.loc[0]?.local_jaccard>=.50&&k.loc[0]?.shared_trigrams>=12)queue.push({candidate_id:q.id,scope,global:k.global[0],local:k.loc[0],status:"manual_review_required"})}
 return{records:all.length,core_cases:rows.length,nkcz:185,core_pairs:all.length*rows.length,extension_directed_pairs:all.length*(all.length-1),exact_ranking_matches:pass,ranking_mismatches:errors,local_queue:queue};
}
const dir=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const root=path.resolve(dir,'../../..');
const read=n=>fs.readFileSync(path.join(dir,n),'utf8');
const base='0b6208d000c0ef2823456a970f60b14782183dfa';
const r=reproduce([read('candidate_cases.jsonl'),read('batch02/candidate_cases.jsonl'),read('batch03/candidate_cases.jsonl')],fs.readFileSync(path.join(root,'outputs/薛己核心医案_结构化样本.md'),'utf8'),read('batch03/parallel_candidates_all_batches.jsonl'),base);
console.log(JSON.stringify(r,null,2));
if(r.exact_ranking_matches!==182||r.ranking_mismatches.length||r.local_queue.length!==3)process.exitCode=1;
