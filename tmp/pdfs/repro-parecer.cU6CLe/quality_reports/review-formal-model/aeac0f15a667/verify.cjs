const fs=require('node:fs'), crypto=require('node:crypto'), assert=require('node:assert/strict');
const text=f=>fs.readFileSync(f,'utf8'),sha=f=>crypto.createHash('sha256').update(fs.readFileSync(f)).digest('hex');
const d='quality_reports/review-formal-model/aeac0f15a667/',r=JSON.parse(text(d+'adjudication.json')),letter=text('quality_reports/2026-12-18_review-formal-model_ia_diffusion_17p.md');
assert.equal(sha(r.source.reviewed_artifact),r.source.sha256);
assert.equal(sha(r.contract.path),r.contract.sha256);
for(const ref of r.review_sources){
 assert.equal(sha(ref.path),ref.sha256);
 assert(letter.includes(text(ref.path)));
 const ids=[...text(ref.path).matchAll(/^(?:### |\*\*)([DTX]\d+) [·—]/gm)].map(m=>m[1]);
 assert.deepEqual(ids,r.findings.filter(x=>x.source_review===ref.review_id).map(x=>x.finding_id));
}
assert.equal(r.findings.length,19);
for(const [path,hash] of Object.entries({
 'output/pdf/ia_diffusion.pdf':'31c5921f41eba0bb89779e4b21de99d3f78e776f5f6795a19cd642174023f5fb',
 'output/video/ia_mais_mercado_menos_poder.mp4':'79dfeabe6731d9c4134e525f51b3330d2fb0d2effb17f6568c731e8e1738997f',
 'quality_reports/2026-12-18_review-formal-model.md':'eb148d6ea02b25915c26314e118d71fa451de7bcff3799a782282d5f4c2ef120',
 'output/video/ia_difusao.mp4':'5e8bd8a4e3f08bd48955c3ac89031be1cf8d595b8c1880f8e5fe1cab93cb8ad5',
 'output/video/ia_difusao_fontes.zip':'20b74fdf0fbeb248c708c89f3915ad5fffb99287b5a21f3af32a8b7dac03acdb'
}))assert.equal(sha(path),hash);
const models=text('data/difusao_ia/processed/modelos.csv').trim().split('\n').slice(1).map(x=>x.replaceAll('"','').split(',')).filter(a=>['continente','acesso','comum'].includes(a[1]));
assert.equal(models.length,6);
const expected={'rand-continente':[109,23.1,7.9,38.3],'rand-comum':[105,23.2,7.1,39.4],'rand-acesso':[107,17.7,-.4,35.8],'ms-continente':[136,8.2,-5.6,21.9],'ms-comum':[105,6,-14.3,26.3],'ms-acesso':[133,4.4,-12.8,21.7]};
for(const [src,id,n,,coef,,lo,hi] of models)assert.deepEqual([n,coef,lo,hi].map(x=>Number(Number(x).toFixed(1))),expected[src+'-'+id]);
console.log('Verified manuscript, old and new artifacts, review hashes, 19 IDs, complete reports and six Table 3 entries.');
