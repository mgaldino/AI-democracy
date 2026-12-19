import {readFileSync,readdirSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
const prev='../3774ed244a64/'
const read=p=>readFileSync(p,'utf8')
const sha=p=>createHash('sha256').update(readFileSync(p)).digest('hex')
const write=(p,s)=>writeFileSync(p,s+'\n')
const c=JSON.parse(read(prev+'argument_contract.json'))
const oldId=c.contract_id, id='ia_diffusion:b31e34bc5502:round1'
const m=Object.fromEntries(read('sha256.txt').trim().split('\n').map(s=>[s.slice(66),s.slice(0,64)]))
assert.equal(c.source.sha256,sha(prev+'ia_diffusion.Rmd'))
assert.equal(c.source.pdf.sha256,sha(prev+'ia_diffusion.pdf'))
assert.equal(m['ia_diffusion.Rmd'],sha('ia_diffusion.Rmd'))
assert.equal(m['output/pdf/ia_diffusion.pdf'],sha('ia_diffusion.pdf'))
assert.equal(m['ia_diffusion.Rmd'],'b31e34bc55025d5024676a35ced1c480ef49f3adb89b22f78f33d2735d851080')
assert.equal(m['output/pdf/ia_diffusion.pdf'],'cb9d2816a8dbaa76f4cd0d13b4c329771bef2eaa9ab8e422f1c978a5a2c85732')
c.source.sha256=m['ia_diffusion.Rmd']
c.source.pdf.sha256=m['output/pdf/ia_diffusion.pdf']
for(let f of c.source.editable_sources){assert(m[f.path]); f.sha256=m[f.path]}
c.contract_id=id
c.document.word_count=13790
const anchors={
C01:'22–47, 51–63, 282, 902',
C02:'76–88, 189–196, 448, 523–535, 603–609',
C04:'129–131, 200–212, 640–649',
C05:'75–88, 297–301, 399, 783–787, 902–906',
C07:'206, 276–278, 395, 895',
C08:'415–444, Table 4',
C09:'448–456, 846–861',
C12:'307–348, 464–468, 742–761, 842, 908',
C13:'170–183, 393, 462, 565–593',
C14:'220–242, 617–638, 822–836',
C15:'356–397, 411, 767–789, 840–842, 867–900',
C16:'172–174, 185, 232–236, 246, 595–597, 822–836',
C17:'282–303, 659–700, 721–736, 912–930',
C18:'183, 599–601',
C19:'166, 220, 246–278, 555–561, 617, 645–649, 910',
C20:'403–411, 793–818, 836–842',
C21:'22, 41, 284–303, 466, 659–736',
C22:'303, 738–740',
C23:'129, 147–160, 214, 466, 519, 611–613',
C24:'129, 206, 270–278, 309–321, 466, 640–655'}
const s=c.synthesis
for(const f of s.evidence_map){assert(anchors[f.claim_id]); f.source_locator=anchors[f.claim_id]}
const e=Object.fromEntries(s.evidence_map.map(f=>[f.claim_id,f]))
e.C02.scope=e.C02.scope.replace('L629','L609')
e.C05.evidence+=' Omitting the first margin at .63 changes +.00534 to −.00452.'
e.C23.evidence+=' A.2 holds buyer terms and second margins fixed and varies first unit costs, leaving later decisions unchanged.'
e.C24.evidence+=' Apply the payment filter again using the modified gain.'
const coord={'495–501, 515, 535':'462–468, 482, 502','166, 232, 665':'166, 220, 649','590, 633, 833':'561, 617, 834','218, 224, 292, 499':'208, 214, 278, 466','216, 621–623':'206, 599–601','441–487, 851':'415–456, 867','94, 566':'94, 537','204–208':'200–204','300, 669':'284, 659','122, 554':'122, 521','127, 568':'127, 539','556–578, 661':'523–549, 645','566–590':'537–561','151, 552':'151, 519','160, 368':'160, 348, 535','419–423':'297–301, 399, 783–787, 906'}
const correct=x=>Object.entries(coord).reduce((a,[b,d])=>a.replaceAll(b,d),x)
s.contribution=correct(s.contribution)
for(const k of ['scope_conditions','non_claims'])s[k]=s[k].map(correct)
for(const k of s.terminology)k.reason=correct(k.reason)
for(const k in s.profile_fields)s.profile_fields[k]=correct(s.profile_fields[k])
const sections=[
['1–89, 458–509','1–3, 14–15','S02 S03 S06','Opening examples, abstract, conclusion and references are preserved. At 462–466 the exception condition applies to the pairwise inference. Each closed share can have its own group of switching administrations. No policy claim extends to adjustable margins.'],
['90–167','3–5','S05','The reduced equations on 135–166 now rely explicitly on 523–561 for individual buyer optimality, integration, best responses and existence. The learning benchmark at 529 is a counterfactual to the common positive repeat gain. No tie, timing or selection rule changed.'],
['168–412','6–13','S02 S05 S06','P1 compares actual shares and P2 tests unchanged sales. The 80/83/84 example remains on 232–236. The payment filter, including its alternative on 278, is separate from imposed release. P3 at 291 uses the same closed benchmark. At 319 uniqueness rescues a national sign reversal without ordering frequencies. The maximum bound at 397 requires the peak at the mandatory share and does not presume attainability of complete deterrence.'],
['413–457, 846–862','13–14, 27','S02 S03','Table 4 and all six counts, map sensitivity checks, uncertainty and caveats remain intact. At 450–456 offers at fixed coverage identify an offer effect. A.6 derives −d under the listed restrictions and distinguishes policy effects and frequencies over elections. Earlier suggestions to vary country coverage are historical only.'],
['510–764','16–23','S02 S03','A.1–A.4 preserve counterexamples and every-pair arguments. Lines 529–544 complete the adoption and effort steps, 565–570 specify the density comparison, 607–613 and 651–655 derive the bound and two sensitivities. The proof over the relatively open set at 675–736 is intact. Lines 750–759 give the separate uniqueness argument and summed political tests.'],
['765–845, 863–930','24–26, 28–29','S02 S03 S05','The inversion, endpoint cases, local tests and three ranges remain under their original assumptions. The separate first-margin comparison at 906 reproduces the illustration, leaving the rational certificate at 912–930 restricted to the prior rule and discretion. No claim about the entire schedule follows from Figure 1.']]
const title='# '+c.document.title
const profile='English · formal · 13,790 source words by wc -w · 29 pages. [SHA-256](sha256.txt) · [Change assessment](revalidation.md).'
let map=[title, '',profile,'','The reader field identifies the original reading. mapa checked all six units for this revision.','','|Unit and original reader|Lines|PDF pages|Function|Dependencies|','|---|---|---|---|---|']
for(let i=0;i<6;i++){
 const sec=c.section_map[i], [loc,pages,deps,summary]=sections[i]
 sec.locator=loc
 sec.revalidated_by='mapa'
 sec.pdf_pages=pages
 if(i===0)sec.evidence=['Figure 1','Table 1','references 472–509']
 if(i===4)sec.claims.push('C23','C24')
 const file=readdirSync(prev+'section_reads').sort()[i]
 const lines=[...sec.claims].map(k=>'|'+k+'|'+e[k].source_locator+'|'+e[k].evidence+'|'+e[k].scope+'|')
 write('section_reads/'+file,['# '+sec.section_id+' · '+sec.title,'','Revalidated by mapa at lines '+loc+', pp. '+pages+'. [Original reading]('+ '../'+prev+'section_reads/'+file+') by '+sec.reader_id+' and subsequent signed updates. Its historical coordinates refer only to those versions. See [hashes](../previous.sha256) and [verification](../revalidation.md).','',summary,'','|Claim|Current lines|Evidence|Scope|','|---|---|---|---|',...lines,'','Nonclaim. '+sec.non_claims.join('. ')+'.','', 'Terms follow the [current contract](../argument_contract.md#terminology). No unresolved question or material ambiguity after reconciliation.'].join('\n'))
 map.push('|'+sec.section_id+' · '+sec.reader_id+'|'+loc+'|'+pages+'|['+sec.title+'](section_reads/'+file+') · '+sec.evidence.join(', ')+'|'+deps+'|')
}
write('section_map.md',map.join('\n'))
c.reconciliation.responses=[
'53–61, 170–174, 284–303, 659, 912 separate fixed risk, frozen demands, the closed schedule and discretion. A.4 alone proves all six comparisons.',
'166, 181, 222–230, 270–278, 649–655 separate actual shares, common bases, imposed release, realizations and inference from funding.',
'286, 659–673, 742–761 compare rules at a common closed reference and count the world cost once. General retention admits ties. P3 is strict.',
'415, 450–456, 848–861 separate the intervention, full publication and variation conditional on an election. No extrapolation across coverage rates.',
'297, 374–381, 777–789 distinguish probability-one patterns, unique predictions and attainable bounds. A tie at a support endpoint has zero probability.']
c.gate.checked_at=new Date().toISOString()
c.gate.reasons=['See revalidation.md for the substantive_scoped comparison with '+oldId+'. Same claim IDs with updated anchors and explicit sensitivity derivations.','The six earlier readings are retained by reference. mapa checked the affected material with the independent reviewer’s final addendum. Interpretive fidelity only.']
write('argument_contract.json',JSON.stringify(c,null,2))
const md=[title,'','## Source-bound identity','',id+' · schema 1.0 · [Structured record](argument_contract.json)','', '[Source](ia_diffusion.Rmd) '+c.source.sha256,'','[PDF](ia_diffusion.pdf) '+c.source.pdf.sha256,'','## Document profile','',profile+' [Section map](section_map.md).','','## Thesis, question, and contribution','',s.research_question,'',s.thesis,'',s.contribution,'','## Core claims','',s.claim_type+'.','',...s.core_claims.map(a=>'- '+a.claim_id+' · '+a.text+' ('+a.strength+')'),'','## Claim → evidence → scope map','','|ID|Current lines|Evidence|Scope|','|---|---|---|---|',...s.evidence_map.map(f=>'|'+f.claim_id+'|'+f.source_locator+'|'+f.evidence+'|'+f.scope+'|'),'','## Profile-specific contract','',...Object.values(s.profile_fields).map(x=>'- '+x),'',...s.scope_conditions.map(x=>'- '+x),'',s.not_applicable.preferred_specification,'','## What the document does not claim','',...s.non_claims.map(x=>'- '+x),'','## Terminology','',...s.terminology.map(x=>'- '+x.preferred+' ('+x.reason+'). Avoid '+x.avoid.join(', ')+'.'),'','## Reconciliation log','',...c.reconciliation.responses.map((x,i)=>'- **'+c.reconciliation.questions[i]+'** '+x),'','## Gate verdict','','**PASS** for fidelity to this version only. [Revalidation](revalidation.md) covers all seven checks, source identity and the transfer of demonstrations. No unresolved ambiguity.']
write('argument_contract.md',md.join('\n'))
