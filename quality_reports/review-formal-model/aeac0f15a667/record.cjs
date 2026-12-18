// From repository root, after manual adjudication.
const fs=require('node:fs'),path=require('node:path'),hash=f=>require('node:crypto').createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const dir=path.relative('.',__dirname)+'/',file='quality_reports/argument_contracts/ia_diffusion/aeac0f15a667/argument_contract.json';
const c=JSON.parse(fs.readFileSync(file)),src=c.source.reviewed_artifact,digest=hash(src);
if(c.gate.status!=='PASS'||digest!==c.source.sha256||hash(c.source.pdf.path)!==c.source.pdf.sha256)throw Error('preflight');
const review_sources=['design','technical','exposition'].map((name,i)=>{const path=dir+name+'.md';return {review_id:'DTX'[i],path,sha256:hash(path)}});
const statuses={C:'CONFIRMED',P:'PARTIAL',R:'REFUTED',U:'UNRESOLVED'};
const findings=fs.readFileSync(dir+'findings.txt','utf8').trim().split('\n').filter(x=>x.trim()).map(line=>{
 const [finding_id,z,type,severity,scientific_dimension,loc,quoted_finding,yes,no,reasoning,proposed_fix_assessment,disposition,check,held]=line.split('|');
 const source_review=finding_id[0],status=statuses[z];
 if(!status||!review_sources.some(x=>x.review_id===source_review)||!disposition)throw Error(line);
 return {finding_id,source_review,quoted_finding,type,severity,scientific_dimension,held_decision:held==='held',status,source_locations:[loc],defect_evidence:yes?[yes]:[],refuting_evidence:no?[no]:[],mechanical_checks:check?[check]:[],reasoning,proposed_fix_assessment,disposition}
});
const summary={total:findings.length,held_decisions:findings.filter(f=>f.held_decision).length};
for(const s of Object.values(statuses))summary[s.toLowerCase()]=findings.filter(f=>f.status===s).length;
const verdict=summary.unresolved?'BLOCKED':summary.confirmed+summary.partial?'READY_FOR_IMPLEMENTATION':'NO_CONFIRMED_DEFECTS';
const record={schema_version:'1.0',adjudication_id:c.contract_id,source:{reviewed_artifact:src,sha256:digest,artifact_intact:true},contract:{required:true,path:file,sha256:hash(file),contract_id:c.contract_id,artifact_sha256:digest,status:'PASS',stale:false},review_sources,findings,summary,adjudication:{verdict,checked_at:new Date().toISOString(),reasons:['The current source and contract match. Only supported defects count. Optional extensions remain with the author. Review carries no authorization to edit.']}};
const md=['# Formal model review · adjudication','## Source and contract identity',src+' · SHA-256 '+digest,c.contract_id+' · PASS · contract SHA-256 '+hash(file),...review_sources.map(x=>x.review_id+' · '+x.path+' · '+x.sha256),'## Executive disposition',Object.entries(summary).map(([k,v])=>k+' '+v).join(' · '),'Findings are normalized individually. Repeated observations count by reader, not by distinct defect. Full wording is retained in the linked round files. Line numbers refer to the Rmd. Numerical checks use [the independent script](check.cjs) and [results](checks.md).','## Findings table',['|ID|Status|Issue|Change|','|---|---|---|---|',...findings.map(x=>'|'+[x.finding_id,x.status,x.quoted_finding,x.proposed_fix_assessment].join('|')+'|')].join('\n'),'## Evidence and reasoning by finding'];
for(const f of findings)md.push('### '+f.finding_id+' · '+f.status,[f.type,f.severity,f.scientific_dimension,...f.source_locations].join(' · '),[...f.defect_evidence,...f.refuting_evidence,f.reasoning,...f.mechanical_checks].join(' '),f.disposition);
md.push('## Unsafe fixes and owner decisions','Keep unique adoption in both regimes for the headline comparison. Do not assign probabilities to roots or infer political valuations from traffic. Do not change financing or political discretion to force a result.',...findings.filter(x=>x.held_decision||['owner_decision','unsafe','needs_design'].includes(x.proposed_fix_assessment)).map(f=>f.finding_id+' · '+f.disposition),'## Unresolved items',findings.filter(x=>x.status==='UNRESOLVED').map(x=>x.finding_id).join(', ')||'None.','## Adjudication verdict',verdict+'. '+record.adjudication.reasons[0]);
fs.writeFileSync(dir+'adjudication.json',JSON.stringify(record,null,2)+'\n');fs.writeFileSync(dir+'adjudication.md',md.join('\n\n')+'\n');
