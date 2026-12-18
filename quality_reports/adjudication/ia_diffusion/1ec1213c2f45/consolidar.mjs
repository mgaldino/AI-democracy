// Na raiz do projeto, executar node quality_reports/adjudication/ia_diffusion/1ec1213c2f45/consolidar.mjs
import fs from 'node:fs'
import {createHash} from 'node:crypto'
import {fileURLToPath} from 'node:url'
import assert from 'node:assert/strict'
const dir = fileURLToPath(new URL('.', import.meta.url))
const read = p=>fs.readFileSync(p,'utf8')
const sha = p=>createHash('sha256').update(fs.readFileSync(p)).digest('hex')
const paper='ia_diffusion.Rmd', digest=sha(paper)
assert.equal(digest,'1ec1213c2f4552c295851a0d9b2b5a724311b70f1696eddad4eb9a32a6fae085')
const base='reports/edmans_review_ia_diffusion_2026-12-18/'
const sources={C:'parecer_contribution',E:'parecer_execution',X:'parecer_exposition',U:'teste/parecer_unico'}
const review_sources=Object.entries(sources).map(([review_id,name])=>{
  const path=base+name+'.md'
  assert.ok(read(path).includes(digest),path)
  return {review_id,path,sha256:sha(path)}
})
const rows=['trio','unico'].flatMap(n=>read(dir+n+'.psv').trim().split(/\r?\n/))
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
    defect_evidence:list(def),refuting_evidence:list(ref),mechanical_checks:['SHA-256 do manuscrito e do parecer conferidos na geração do registro.'],reasoning,proposed_fix_assessment,disposition}
})
const counts=ff=>({total:ff.length,...Object.fromEntries(['CONFIRMED','PARTIAL','REFUTED','UNRESOLVED'].map(s=>[s.toLowerCase(),ff.filter(f=>f.status===s).length])),held_decisions:ff.filter(f=>f.held_decision).length})
const summary=counts(findings)
const verdict=summary.unresolved?'BLOCKED':summary.confirmed+summary.partial?'READY_FOR_IMPLEMENTATION':'NO_CONFIRMED_DEFECTS'
const reasons=['Manuscrito conferido. Não há contrato formal exigido nesta leitura. A autorização se restringe ao parecer e à comparação.']
if(summary.unresolved) reasons.push('Há item sem evidência suficiente. Ver pendências abaixo.')
const record={schema_version:'1.0',adjudication_id:'ia_diffusion:'+digest.slice(0,12)+':round1',source:{reviewed_artifact:paper,sha256:digest,artifact_intact:true},
contract:{required:false,path:null,sha256:null,contract_id:null,artifact_sha256:null,status:null,stale:false},review_sources,findings,summary,adjudication:{verdict,checked_at:new Date().toISOString(),reasons}}
const md=['# Adjudicação dos pareceres Edmans','',paper+' · SHA-256 `'+digest+'`','',...review_sources.map(r=>'- '+r.review_id+' · '+r.path+' · `'+r.sha256+'`'),'','## Decisão','',verdict,'',...reasons,'','## Contagens por formato antes de reunir críticas equivalentes','','| Formato | Total | Confirmadas | Parciais | Refutadas | Sem decisão | Decisões mantidas |','|---|---:|---:|---:|---:|---:|---:|']
for(const [name,ff] of [['Trio',findings.filter(f=>f.source_review!=='U')],['Leitor único',findings.filter(f=>f.source_review==='U')],['Total',findings]]) md.push('| '+name+' | '+Object.values(counts(ff)).join(' | ')+' |')
md.push('','## Achados','','| ID | Situação | Questão |','|---|---|---|',...findings.map(f=>'| '+f.finding_id+' | '+f.status+' | '+f.quoted_finding+' |'),'','## Fundamentação')
for(const f of findings){
  md.push('','### '+f.finding_id+' · '+f.status,'',f.quoted_finding,'',f.source_locations[0]+' · '+f.type+' · '+f.severity+' · '+f.scientific_dimension,'')
  for(const s of f.defect_evidence) md.push('**Evidência favorável.** '+s,'')
  for(const s of f.refuting_evidence) md.push('**Evidência contrária.** '+s,'')
  md.push(f.reasoning,'','**'+f.proposed_fix_assessment+'** · '+f.disposition)
}
for(const [name,check] of [['Decisões mantidas',f=>f.held_decision],['Escolhas do autor',f=>f.proposed_fix_assessment==='owner_decision'],['Propostas inseguras',f=>f.proposed_fix_assessment==='unsafe'],['Pendências',f=>f.status==='UNRESOLVED']]) md.push('','## '+name,'',findings.filter(check).map(f=>f.finding_id).join(', ')||'Nenhuma.')
md.push('','## Veredicto','',verdict,'',record.adjudication.checked_at)
fs.writeFileSync(dir+'adjudication_round1.json',JSON.stringify(record,null,2)+'\n')
fs.writeFileSync(dir+'adjudication_round1.md',md.join('\n')+'\n')
console.log(md.slice(14,22))
