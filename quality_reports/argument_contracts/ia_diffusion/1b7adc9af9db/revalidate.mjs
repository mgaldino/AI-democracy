import {readFileSync,readdirSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
const prev='../b31e34bc5502/'
const read=p=>readFileSync(p,'utf8')
const sha=p=>createHash('sha256').update(readFileSync(p)).digest('hex')
const write=(p,s)=>writeFileSync(p,s+'\n')
const c=JSON.parse(read(prev+'argument_contract.json'))
const oldId=c.contract_id, id='ia_diffusion:1b7adc9af9db:round1'
const m=Object.fromEntries(read('sha256.txt').trim().split('\n').map(s=>[s.slice(66),s.slice(0,64)]))
assert.equal(c.source.sha256,sha(prev+'ia_diffusion.Rmd'))
assert.equal(c.source.pdf.sha256,sha(prev+'ia_diffusion.pdf'))
assert.equal(m['ia_diffusion.Rmd'],sha('ia_diffusion.Rmd'))
assert.equal(m['output/pdf/ia_diffusion.pdf'],sha('ia_diffusion.pdf'))
assert.equal(m['ia_diffusion.Rmd'],'1b7adc9af9db10faac15971f0db9ec9f97d8d7e11e6fb4095d54320b9165d710')
assert.equal(m['output/pdf/ia_diffusion.pdf'],'6f264c6602157c6c643de98dbce71b0331592775ca3d6879f167f99f85989dc0')
c.source.sha256=m['ia_diffusion.Rmd']
c.source.pdf.sha256=m['output/pdf/ia_diffusion.pdf']
for(let f of c.source.editable_sources){assert(m[f.path]); f.sha256=m[f.path]}
c.contract_id=id
Object.assign(c.document,{word_count:14252,page_count:30,substantive_sections:7})
const loc=n=>n<49?n:n<133?n-2:n<187?n-4:n<216?n-6:n<280?n-8:n<307?n-10:n<401?n-12:n<446?n-14:n<763?n-16:n+9
const adjust=x=>x.replace(/\d+/g,k=>String(loc(Number(k))))
const s=c.synthesis
for(const f of s.evidence_map)f.source_locator=adjust(f.source_locator)
const e=Object.fromEntries(s.evidence_map.map(f=>[f.claim_id,f]))
e.C02.scope=e.C02.scope.replace('L609','L593')
e.C12.source_locator='297–336, 448–452, 726–745, 851, 917'
e.C12.scope='Only μ varies, common election, separate decisions, additive unit markets. Compare the larger imposed total to one cost using one closed vector. World guarantee requires a national guarantee, so C14 applies to at least one country even without the ratio assumption.'
e.C13.scope+=' A density rising strictly from zero up to its mode fails the test below its mode. C25 gives a different sufficient condition.'
e.C13.source_locator='166–179, 210, 381, 446, 549–577'
e.C18.evidence+=' Replicating that pair across countries produces an isolated worldwide gain with no fall in frequency.'
e.C18.source_locator+=', 734'
e.C18.scope='Existence for one pair. This example has multiple prior roots and does not require a unimodal density.'
e.C22.source_locator='274–285, 722–724'
e.C23.evidence+=' At fixed n a higher open B further raises the loss from suspension. Effort can rise along with p, so the sign of the change in Q is undetermined.'
e.C23.source_locator+=', 749–751'
const add=(claim_id,text,strength,source_locator,evidence,scope)=>{
 s.core_claims.push({claim_id,text,strength})
 const record={claim_id,source_locator,evidence,scope}
 s.evidence_map.push(record)
 e[claim_id]=record
}
add('C25','A single worldwide gain under discretion implies a national reversal and a fall in demand frequency somewhere if each country has one open share under the prior rule.','sufficient hypothesis, Corollary 1 interpretation','168, 297–307, 579–585, 726–734','For fixed closed shares each prior open minimum lies below the closed reference. Under prior uniqueness any discretionary gain places the new share above the prior root, where the prior residual is negative. A lower frequency is required to reach zero.','Given release at baseline prices. No ratio condition or discretionary uniqueness needed. Multiplicity under the prior rule can defeat the inference. A guarantee in C14 compares decisions at one fixed base.')
add('C26','Strict financing reversal and US preference have separate tests after a change in margins.','exact sensitivity over recalculated equilibria','200–208, 281–293, 595–597, 643–657, 705–714, 730, 749–770','Beijing needs max b* < C < min bD. The baseline slacks bound the rise in the former and the decline in the latter. Washington needs κ1+κ2 below the minimum of [(m1+m2)Δn+VO−VF]/nO. Sum benefits by rule before taking extrema, and sum numerator and denominator separately for a common worldwide cut.','Fix closed terms and apply one new set of open terms to all rules. Recompute all open roots and option values. Check expansion separately. In the construction 4/15 applies to expected alignment and 2/39 to a first-period cost increase alone. The equal price cut bound concerns complete deterrence only.')
const adjustParen=x=>x.replace(/\([0-9–, ]+\)/g,adjust)
s.contribution=adjustParen(s.contribution)
for(const k of ['scope_conditions','non_claims'])s[k]=s[k].map(adjustParen)
for(const k of s.terminology)k.reason=adjust(k.reason)
for(const k in s.profile_fields)s.profile_fields[k]=adjustParen(s.profile_fields[k])
s.profile_fields.propositions+=' A.4 adds C25 and C26.'
s.profile_fields.assumptions+=' C26 considers revised positive margins and a common revised open B for both dates (749–751).'
s.non_claims.push('No universal cutoff for a price reduction, no inference that financing requires complete deterrence, and no guarantee of fewer demands from a single gain alone with several prior roots (307, 734, 749–770).')
c.section_map[2].claims.push('C25','C26')
Object.assign(c.section_map[4],{title:'A.1–A.3',claims:['C02','C04','C13','C14','C16','C18','C19','C23','C24'],evidence:['Propositions 1–2, Table 2'],non_claims:['The density condition is sufficient for the pairwise result. The guarantee argument does not use it']})
c.section_map.push({section_id:'S07',reader_id:'fidelidade_final',title:'A.4',function:'Reversal, national implications and margin compression',claims:['C04','C12','C17','C18','C21','C22','C23','C25','C26'],evidence:['Proposition 3, Corollary 1, revised margins'],non_claims:['No unique equilibrium required throughout the reversal region','No endogenous pricing game'],ambiguities:[]})
const sections=[
['1–87, 442–493','1–3, 14–15','S02 S03 S06 S07','The example is now part of the opening. The conclusion at 446–452 preserves the conditional frequency result and the independent guarantee requirement at each original share.'],
['88–163','3–5','S05 S07','The same two dates, timing, common learning gain, tie treatment and adoption equation apply. Changes in rates or costs enter the sensitivity test in S07.'],
['164–398','6–13','S02 S05 S06 S07','The density test at 172 and counterexample at 210 concern a pair. Lines 214–220 compare decisions at a common base under a guarantee. In 305–307 the distinction is between a worldwide guarantee and a single worldwide gain. C25 is sufficient even without C13. The numerical thresholds in 293 refer only to the construction.'],
['399–441, 855–871','13–14, 28','S02 S03','The classified associations, six counts, map sensitivity and uncertainty are unchanged. At 432–440 individual offers and universal release still differ. A single common election does not identify frequencies over elections.'],
['494–640','16–20','S02 S03 S07','The endpoint signs and constant-frequency residuals at 533–545 and 579–581 support the new proof in S07. The paid counterexample at 583–585 uses multiple roots. Lines 595–597 compare given margins and 605–618 use fixed sales.'],
['774–854, 872–939','25–27, 29–30','S02 S03 S05 S07','All inversion and illustration conditions remain intact. The first-sale comparison at 915 concerns Table 1. The certificate at 921–939 concerns only the prior rule and discretion. Neither is a pricing exercise.'],
['641–773','20–24','S02 S03 S05','Financing holds the closed benchmark fixed. At 734 it is enough for each prior rule to have one open root, because every higher discretionary root requires a frequency reduction. At 749–770 positive margins and open B may change together. At 764 world totals precede extrema. The price bound at 766–770 tests complete deterrence.']]
const title='# '+c.document.title
const profile='English · formal · 14,252 source words by wc -w · 30 pages. [SHA-256](sha256.txt) · [Change assessment](revalidation.md).'
let map=[title, '',profile,'','Reader IDs refer to the earlier readings for S01–S06. fidelidade_final revalidated the affected claims and separated A.4 into S07.','','|Unit and reader|Lines|PDF pages|Function|Dependencies|','|---|---|---|---|---|']
for(let i=0;i<7;i++){
 const sec=c.section_map[i], [loc,pages,deps,summary]=sections[i]
 sec.locator=loc
 sec.revalidated_by='fidelidade_final'
 sec.pdf_pages=pages
 if(i===0)sec.evidence=['Figure 1','Table 1','references 456–493']
 const file=readdirSync(prev+'section_reads').sort()[i===6?4:i]
 const lines=[...sec.claims].map(k=>'|'+k+'|'+e[k].source_locator+'|'+e[k].evidence+'|'+e[k].scope+'|')
 const dest=i===6?'section_07_financing.md':file
 const orig=i===6?'r4proofs':sec.reader_id
 write('section_reads/'+dest,['# '+sec.section_id+' · '+sec.title,'','Checked by fidelidade_final at lines '+loc+', pp. '+pages+'. [Previous reading]('+ '../'+prev+'section_reads/'+file+') links to the original by '+orig+'. Historical coordinates apply only to those versions. See [hashes](../previous.sha256) and [verification](../revalidation.md).','',summary,'','|Claim|Current lines|Evidence|Scope|','|---|---|---|---|',...lines,'','Nonclaim. '+sec.non_claims.join('. ')+'.','', 'Terms follow the [current contract](../argument_contract.md#terminology). No unresolved question or material ambiguity after reconciliation.'].join('\n'))
 map.push('|'+sec.section_id+' · '+sec.reader_id+'|'+loc+'|'+pages+'|['+sec.title+'](section_reads/'+dest+') · '+sec.evidence.join(', ')+'|'+deps+'|')
}
write('section_map.md',map.join('\n'))
c.reconciliation.responses=c.reconciliation.responses.map(x=>x.replace(/^[0-9–, ]+/,adjust))
c.reconciliation.questions[2]='S03 S07 Which financing reference and aggregate?'
c.reconciliation.questions.push('S03 S05 S07 What follows without the ratio restriction?','S03 S07 Which cutoff tests financing?')
c.reconciliation.responses.push('305–307 and 734 give a national guarantee under a world guarantee. For one gain, prior uniqueness suffices for reversal and lower frequency somewhere. Multiple prior shares allow the 583–585 counterexample.','293 and 749–770 separate alignment, ex ante payoff and deterrence. Only the isolated first cost increase has the stated 2/39 ceiling.')
c.gate.checked_at=new Date().toISOString()
c.gate.reasons=['See revalidation.md for the substantive_scoped comparison with '+oldId+'. C25 and C26 capture the new results.','fidelidade_final checked the revised passages and their dependencies against the independent mathematics review. The original readings remain available. Interpretive fidelity only.']
write('argument_contract.json',JSON.stringify(c,null,2))
const md=[title,'','## Source-bound identity','',id+' · schema 1.0 · [Structured record](argument_contract.json)','', '[Source](ia_diffusion.Rmd) '+c.source.sha256,'','[PDF](ia_diffusion.pdf) '+c.source.pdf.sha256,'','## Document profile','',profile+' [Section map](section_map.md).','','## Thesis, question, and contribution','',s.research_question,'',s.thesis,'',s.contribution,'','## Core claims','',s.claim_type+'.','',...s.core_claims.map(a=>'- '+a.claim_id+' · '+a.text+' ('+a.strength+')'),'','## Claim → evidence → scope map','','|ID|Current lines|Evidence|Scope|','|---|---|---|---|',...s.evidence_map.map(f=>'|'+f.claim_id+'|'+f.source_locator+'|'+f.evidence+'|'+f.scope+'|'),'','## Profile-specific contract','',...Object.values(s.profile_fields).map(x=>'- '+x),'',...s.scope_conditions.map(x=>'- '+x),'',s.not_applicable.preferred_specification,'','## What the document does not claim','',...s.non_claims.map(x=>'- '+x),'','## Terminology','',...s.terminology.map(x=>'- '+x.preferred+' ('+x.reason+'). Avoid '+x.avoid.join(', ')+'.'),'','## Reconciliation log','',...c.reconciliation.responses.map((x,i)=>'- **'+c.reconciliation.questions[i]+'** '+x),'','## Gate verdict','','**PASS** for fidelity to this version only. [Revalidation](revalidation.md) covers all seven checks, source identity and the changed scope of inference and pricing sensitivity. No unresolved ambiguity.']
write('argument_contract.md',md.join('\n'))
