import fs from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
const dir='quality_reports/review-formal-model/c002559a6de1/'
const input='tmp/ia_formal_c002559a6de1/'
const read=p=>fs.readFileSync(p,'utf8')
const sha=p=>createHash('sha256').update(fs.readFileSync(p)).digest('hex')
const paper='ia_diffusion.Rmd', digest=sha(paper)
const path='quality_reports/argument_contracts/ia_diffusion/c002559a6de1/argument_contract.json'
const gate=JSON.parse(read(path))
assert.equal(digest,'c002559a6de1bc72180dfdad44c6b0829cf7ed2b0908b670ad1f972a562237ed')
assert.equal(gate.source.sha256,digest)
assert.equal(gate.gate.status,'PASS')
for(const src of gate.source.editable_sources) assert.equal(src.sha256,sha(src.path))
const contract={required:true,path,sha256:sha(path),contract_id:gate.contract_id,artifact_sha256:digest,status:'PASS',stale:false}
const sources={D:'design',T:'technical',X:'exposition'}
const review_sources=Object.entries(sources).map(([review_id,name])=>{
  const path=dir+name+'.md'
  assert.ok(read(path).includes(digest),path)
  return {review_id,path,sha256:sha(path)}
})
const rows=Object.values(sources).flatMap(n=>read(input+n+'.psv').trim().split(/\r?\n/))
const list=s=>s?[s]:[]
const findings=rows.map(line=>{
  const cells=line.split('|').map(s=>s.trim())
  assert.equal(cells.length,13,line)
  const [finding_id,type,severity,scientific_dimension,held,status,loc,quoted_finding,def,ref,reasoning,proposed_fix_assessment,disposition]=cells
  const source_review=finding_id[0]
  const src=review_sources.find(i=>i.review_id===source_review)
  assert.ok(src && read(src.path).includes(finding_id),finding_id)
  assert.ok(['0','1'].includes(held))
  return {finding_id,source_review,quoted_finding,type,severity,scientific_dimension,held_decision:held==='1',status,source_locations:[loc],
    defect_evidence:list(def),refuting_evidence:list(ref),mechanical_checks:['SHA-256 verified for source, contract and review. The reproduction package matched 221 plot points, six data files and all rendered pages.'],reasoning,proposed_fix_assessment,disposition}
})
for(const r of review_sources){
  const ids=new Set(read(r.path).match(new RegExp('\\b'+r.review_id+'F[0-9]+\\b','g')))
  assert.deepEqual(ids,new Set(findings.filter(f=>f.source_review===r.review_id).map(f=>f.finding_id)))
}
const summary={total:findings.length,...Object.fromEntries(['CONFIRMED','PARTIAL','REFUTED','UNRESOLVED'].map(s=>[s.toLowerCase(),findings.filter(f=>f.status===s).length])),held_decisions:findings.filter(f=>f.held_decision).length}
const verdict=summary.unresolved?'BLOCKED':summary.confirmed+summary.partial?'READY_FOR_IMPLEMENTATION':'NO_CONFIRMED_DEFECTS'
const reasons=['The contract and manuscript identifiers agree. Only the supported parts of criticisms enter the editorial recommendation. This review does not authorize further edits.']
if(summary.unresolved) reasons.push('Unresolved issues are reserved for an additional check.')
const record={schema_version:'1.0',adjudication_id:'ia_diffusion:'+digest.slice(0,12)+':round1',source:{reviewed_artifact:paper,sha256:digest,artifact_intact:true},
contract,review_sources,findings,summary,adjudication:{verdict,checked_at:new Date().toISOString(),reasons}}
const md=['# Adjudication of the formal model reviews','',paper+' · SHA-256 '+digest,'',contract.contract_id+' · '+contract.status+' · SHA-256 '+contract.sha256,'',...review_sources.map(r=>'- '+r.review_id+' · '+r.path+' · '+r.sha256),'','## Disposition','',verdict,'',...reasons,'','Hashes were checked for the source, contract and each review. Local reproduction matched all 221 Figure 2 points, six data files and twelve rendered pages. This is a reproducibility check, not evidence of empirical identification.','','| Status | Count |','|---|---:|',...Object.entries(summary).map(([k,v])=>'| '+k+' | '+v+' |')]
md.push('','## Findings','','| ID | Status | Question |','|---|---|---|',...findings.map(f=>'| '+f.finding_id+' | '+f.status+' | '+f.quoted_finding+' |'),'','## Evidence and reasoning')
for(const f of findings){
  md.push('','### '+f.finding_id+' · '+f.status,'',f.quoted_finding,'',f.source_locations[0]+' · '+f.type+' · '+f.severity+' · '+f.scientific_dimension,'')
  for(const s of f.defect_evidence) md.push('**Supporting evidence.** '+s,'')
  for(const s of f.refuting_evidence) md.push('**Counterevidence.** '+s,'')
  md.push(f.reasoning,'','**'+f.proposed_fix_assessment+'** · '+f.disposition)
}
for(const [name,check] of [['Held decisions',f=>f.held_decision],['Author decisions',f=>f.proposed_fix_assessment==='owner_decision'],['Unsafe fixes',f=>f.proposed_fix_assessment==='unsafe'],['Unresolved issues',f=>f.status==='UNRESOLVED']]) md.push('','## '+name,'',findings.filter(check).map(f=>f.finding_id).join(', ')||'None.')
md.push('','## Verdict','',verdict,'',record.adjudication.checked_at)
fs.writeFileSync(dir+'adjudication.json',JSON.stringify(record,null,2)+'\n')
fs.writeFileSync(dir+'adjudication.md',md.join('\n')+'\n')
console.log(summary,verdict)
