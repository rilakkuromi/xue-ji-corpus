#!/usr/bin/env node
// Read-only AUX review export. No write to Git, no new patient assignment.
import {execFileSync} from "node:child_process";
import {mkdirSync,writeFileSync} from "node:fs";
import {resolve} from "node:path";
import {createHash} from "node:crypto";
function materialize(index, anchors, candidates, files) {
  const seen=new Set(), out=[];
  for(const row of index) {
    if(seen.has(row.anchor_id)) throw Error("duplicate "+row.anchor_id);
    seen.add(row.anchor_id);
    const [p,n]=row.main_anchor;
    const a=anchors[p-1].records[n-1];
    if(a.anchor_id!==row.anchor_id || a.volume!==row.volume || a.source_line!==row.source_line || a.column!==row.source_column) throw Error("anchor mismatch "+row.anchor_id);
    let c=null;
    if(row.provisional_candidate) {
      const q=row.provisional_candidate;
      c=candidates[q.part-1].records[q.record-1];
      if(c.candidate_id!==q.id || c.anchor_id!==row.anchor_id) throw Error("candidate mismatch "+row.anchor_id);
    }
    const evidence=row.refs.map(r=>{
      const record=files[r.f]?.[r.n-1];
      if(!record) throw Error("missing evidence "+r.f+":"+r.n);
      return {pointer:r,record};
    });
    out.push({schema_version:"b87-review-envelope-1",anchor_id:row.anchor_id,
      review_route:row.review_route,mainline_acceptance:"not_confirmed",
      eligible_as_new_confirmed_case:false,independent_patient_count:null,
      original_anchor:a,machine_candidate:c,evidence,
      source_position:{volume:row.volume,line:row.source_line,column:row.source_column}});
  }
  if(seen.size!==anchors.reduce((n,f)=>n+f.records.length,0)) throw Error("missing anchor");
  const cc=candidates.flatMap(f=>f.records);
  const exported=out.filter(r=>r.machine_candidate).map(r=>r.machine_candidate.candidate_id);
  if(exported.length!==cc.length || new Set(exported).size!==cc.length || cc.some(r=>!exported.includes(r.candidate_id))) throw Error("candidate coverage mismatch");
  return out;
}
const inputRef="404afa46d2823253b378063762989979da28c141", inputRoot="research/expansion/xj08-aux-source-acquisition/EXTRACTION/MAINLINE_INTAKE_20261229/B87_UNIFIED_HANDOFF_20261230";
const repo=resolve(process.argv[2]||"."), destination=resolve(process.argv[3]||"./b87-review-export");
function read(ref,path,expected) {
 const data=execFileSync("git",["-C",repo,"show",ref+":"+path],{maxBuffer:32*1024*1024});
 if(expected){
   const actual=createHash("sha1").update("blob "+data.length+"\0").update(data).digest("hex");
   if(actual!==expected)throw Error("blob mismatch "+path);
 }
 return data.toString("utf8");
}
function parseLines(s){return s.trimEnd().split("\n").filter(Boolean).map(JSON.parse)}
const m=JSON.parse(read(inputRef,inputRoot+"/MANIFEST.json"));
const index=[1,2,3,4].flatMap(n=>parseLines(read(inputRef,inputRoot+"/ANCHOR_INDEX_0"+n+".jsonl")));
const anchorParts=m.main_anchor_parts.map(p=>JSON.parse(read(m.fixed_mainline_head,m.mainline_root+p)));
const candidateParts=m.main_provisional_parts.map(p=>JSON.parse(read(m.fixed_mainline_head,m.mainline_root+p)));
const files={};
for(const [f,v] of Object.entries(m.file_ids)){
 files[f]=parseLines(read(m.fixed_aux_head,m.root+"/"+v.path,v.blob));
 if(files[f].length!==v.records)throw Error("row count "+f);
}
const rows=materialize(index,anchorParts,candidateParts,files);
for(const r of rows)for(const e of r.evidence){
 const f=m.file_ids[e.pointer.f];
 e.frozen_source={repository:m.source_repo,commit:m.fixed_aux_head,path:m.root+"/"+f.path,blob:f.blob,physical_jsonl_line:e.pointer.n};
}
const priority=rows.filter(r=>r.review_route!=="source_match_or_recall_only");
const counts={};for(const r of rows)counts[r.review_route]=(counts[r.review_route]||0)+1;
const summary={rows:rows.length,machine_candidates:rows.filter(r=>r.machine_candidate).length,evidence_references:rows.reduce((n,r)=>n+r.evidence.length,0),priority_rows:priority.length,routes:counts,not_confirmed_cases:true,inputRef};
if(rows.length!==562 || summary.machine_candidates!==212 || summary.evidence_references!==878 || priority.length!==101 || rows.some(r=>r.eligible_as_new_confirmed_case))throw Error("frozen coverage changed");
mkdirSync(destination,{recursive:true});
const save=(n,rs)=>writeFileSync(resolve(destination,n),rs.map(r=>JSON.stringify(r)).join("\n")+"\n",{flag:"wx"});
save("review_envelopes.jsonl",rows);
save("priority_review.jsonl",priority);
save("supplemental_not_anchor.jsonl",parseLines(read(inputRef,inputRoot+"/SUPPLEMENTAL_NOT_ANCHOR.jsonl")));
writeFileSync(resolve(destination,"summary.json"),JSON.stringify(summary,null,2)+"\n",{flag:"wx"});
console.log(JSON.stringify(summary,null,2));
