// Uso em ambiente local: node medir_tokens.mjs caminho1.jsonl ... caminho4.jsonl
// Somente metadados de identidade, fim da tarefa e contagens, sem expor prompts.
import fs from 'node:fs'
import assert from 'node:assert/strict'
const nomes = ['ed_contribution','ed_execution','ed_exposition','ed_unico']
const arquivos = process.argv.slice(2)
assert.equal(arquivos.length, nomes.length)
const linhas = []
for (const [i, arquivo] of arquivos.entries()) {
  const eventos = fs.readFileSync(arquivo,'utf8').trim().split('\n').map(s=>JSON.parse(s))
  const meta = eventos.find(e=>e.type==='session_meta').payload
  assert.equal(meta.source.subagent.thread_spawn.parent_thread_id,'01a2898f-3f92-7200-a3f7-fc49977097c5')
  assert.ok(JSON.stringify(meta).includes('"/root/'+nomes[i]+'"'))
  const msgs = eventos.filter(e=>e.type==='event_msg').map(e=>e.payload)
  const counts = msgs.filter(m=>m.type==='token_count' && m.info?.total_token_usage)
  assert.ok(msgs.some(m=>m.type==='task_complete'), 'Execução incompleta')
  const u = counts.at(-1).info.total_token_usage
  assert.equal(u.input_tokens+u.output_tokens,u.total_tokens)
  assert.ok(u.input_tokens>=u.cached_input_tokens)
  linhas.push({leitor:nomes[i],id:meta.id,entrada:u.input_tokens,cache:u.cached_input_tokens,
    saida:u.output_tokens,total:u.total_tokens,sem_cache:u.total_tokens-u.cached_input_tokens})
}
const total = {leitor:'trio',id:'-'}
for (const k of ['entrada','cache','saida','total','sem_cache']) {
  total[k]=linhas.slice(0,3).reduce((s,r)=>s+r[k],0)
}
const pt = n=>n.toLocaleString('pt-BR')
console.log('# Uso de tokens por leitor\n')
console.log('Último total acumulado de cada execução encerrada. Cache já incluído na entrada. A saída inclui raciocínio. O total sem cache soma entrada não armazenada e saída. Não equivale a preço.\n')
console.log('| Leitor | Entrada | Em cache | Saída | Total | Sem cache |')
console.log('|---|---:|---:|---:|---:|---:|')
for (const r of [...linhas,total]) console.log('| '+r.leitor+' | '+[r.entrada,r.cache,r.saida,r.total,r.sem_cache].map(pt).join(' | ')+' |')
for (const k of ['total','sem_cache']) console.log('\nRazão trio / único ('+k+') = '+(total[k]/linhas[3][k]).toFixed(3))
console.log('\n## Execuções locais de 18/12/2026 em ordem de argumentos\n')
for (const r of linhas) console.log('- '+r.leitor+' '+r.id)
