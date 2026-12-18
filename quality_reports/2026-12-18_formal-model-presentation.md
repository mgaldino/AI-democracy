# Como apresentar a expansão comercial e a perda de influência

**Parecer independente de exposição, 18/12/2026.** Li o [manuscrito](../ia_diffusion.Rmd) completo, incluindo A.1–A.6, na versão SHA-256 `1ec1213c2f4552c295851a0d9b2b5a724311b70f1696eddad4eb9a32a6fae085`. Os localizadores abaixo valem para essa versão. Consultei as contas e as provas indicadas, sem executar cálculos novos ou alterar o artigo.

**Prioridade 1. Mostrar quando a decisão de Washington muda o sinal comercial.** A Tabela 1 já mostra que os dois governos podem ganhar com a abertura. Nas duas últimas linhas, a proteção privada bastaria para ampliar a contratação mesmo com o risco de corte congelado. O exemplo complementar escolhido por Manoel mostra por que a decisão política pode ser decisiva.

### Onde entra o exemplo complementar

Na apresentação da Tabela 1 (linhas 41–64), preservar os três mercados. Identificar a abertura da primeira linha como contrafactual, pois Pequim prefere reter. Na retomada da tabela (linha 143), explicar o ganho de 16 pontos percentuais. Ao manter primeiro o risco de corte em 45,6%, a menor perda por corte acrescenta 11,4 pontos e a concorrência retira 6,8. A passagem a risco zero acrescenta outros 11,4. Essa [decomposição](../reports/edmans_review_ia_diffusion_2026-12-18/carta_editorial.md) depende da ordem adotada.

**Logo após a linha 143**, voltar ao mercado com $\mu=1{,}50$. Alterar somente $\ell_O$ de 0,25 para 0,36 e conservar $b_O=0{,}56$. A cópia agora protege menos a operação após um corte. A pergunta é se a seguradora ainda escolheria o serviço americano com a exigência mantida.

**Quadro 1. Fração de todas as firmas do mercado que escolhem o serviço americano para a mesma tarefa.** Valores sintéticos das [contas externas](2026-12-18_ia_reacao_contas.md), coluna “Um parâmetro”.

| Comparação | Participação | O que o leitor aprende |
|---|---:|---|
| Pesos fechados | 40% | Equilíbrio inicial de referência. |
| Cópia disponível, risco fixado em $q_F$ | 39,584% | Exercício contábil. A proteção direta já não compensa a concorrência. |
| Cópia disponível, certificação imposta a toda administração | 37,192% | Contrafactual com respostas das firmas, do parceiro e da autoridade que decide a exceção. A probabilidade de corte chega a 52,24%. |
| Cópia disponível, Washington escolhe se exige | 56% | Equilíbrio de abertura. Nenhuma administração exige. O alinhamento adicional cai de 0,24 para zero. |

No corpo cabem três frases com essas comparações. O quadro é uma alternativa. As duas linhas intermediárias respondem a perguntas distintas e não formam uma sequência temporal. A reação de Washington inverte o sinal **neste exemplo**. Após apresentar o incentivo de Pequim (linha 151), vale acrescentar que, com exigência imposta, seu ganho seria negativo, contra $+0{,}024$ quando Washington escolhe. Isso liga a política americana à própria oferta de proteção.

**Cuidado com a prova.** A.3 usa hipóteses sobre todas as previsões admissíveis. O [script inspecionado](../model/verificar_ia_reacao_indispensavel.R) trata o novo caso separadamente. Recomendo um parágrafo em A.5, antes do contraexemplo de lucro. Expor como as cotas superiores de $n+\pi_O Q_O$ nos três subintervalos terminados em 0,35, 0,40 e 0,43 ficam abaixo de $b_O$, excluindo soluções até $n=0{,}43$. Dali em diante $T_O$ cresce e já supera o maior valor eleitoral, restando $n_O=b_O$. Registrar as cotas e a justificativa da monotonicidade. Manter o exercício em $\mu=1{,}50$. A alternativa $(0{,}53;0{,}30)$ também inverte o sinal, porém altera duas primitivas e a participação final. Pode permanecer na nota.

### Prioridade 2. Caracterizar o equilíbrio do jogo inteiro

Na linha 123, distinguir uma raiz de adoção da escolha inicial de Pequim. Cada raiz implementa uma regra de compra por tipo $x$, acompanhada das decisões ótimas após cada história pública. Um par de continuações, uma por acesso, determina o incentivo a publicar. Recusa e ausência de oferta levam à mesma continuação. A identidade de $\Delta n$ vale para qualquer par de raízes, cada risco avaliado na sua raiz.

Após a linha 163, reunir em um parágrafo os três critérios **sob as hipóteses suficientes da proposição**. A participação cresce exatamente quando $b_O\in I_F$ e $Q_F(b_O)>b_F-b_O$. Pequim publica se e somente se $v a_F>(1+\phi)R$. Washington prefere a publicação se $\mu<\mu^*$ e fica indiferente na igualdade, enquanto persistirem os padrões políticos especificados. Só Pequim escolhe. O leitor pode assim reconstruir por que as duas últimas linhas dão o mesmo lucro às firmas e preferências distintas a Washington.

### Prioridade 3. Um gráfico de regiões, se houver espaço

**Figura 2 proposta, após a linha 165.** “Escolha de Pequim e preferência de Washington conforme o valor bilateral do alinhamento, com os parâmetros da Tabela 1.” No eixo horizontal, $\mu$ em unidades de valor por unidade de alinhamento, a partir de 0,05. Usar duas linhas categóricas, uma por governo. Marcar 0,35, 1,50 e 1,80. Uma terceira linha opcional mostra o sinal da variação do lucro americano.

- Hachurar as faixas fechadas de multiplicidade em $F$ e $O$, aproximadamente $[1{,}063333;1{,}363278]$ e $[2{,}483223;2{,}819527]$. Há duas raízes nos extremos exatos e três no interior para o acesso indicado. Não ligar soluções através das faixas. Marcar 1,20 como exemplo de A.6.
- Abaixo da primeira faixa, ambos preferem retenção. Entre as faixas, Pequim publica. Washington prefere abertura abaixo de 1,68, empata em 1,68 e prefere retenção acima. Após a segunda faixa, ambos preferem retenção, embora a abertura aumentasse o lucro americano.

Os limites e sinais vêm do [fechamento técnico, provas 11–12, tabelas 5–6 e prova 16](../model/ia_fechamento_provas.tex). Para publicar o gráfico, incorporar a derivação pertinente ao apêndice ou suplemento. A.6 sozinho cobre apenas 1,20. O gráfico é uma proposta para a parametrização original. A região de unicidade calculada ali é mais ampla que a garantida pelas condições suficientes de A.3. As fronteiras não se transferem ao exemplo complementar.

Se o autor preferir manter o apêndice curto, substituir o gráfico por três linhas junto a A.6, com as participações fechadas de 40%, 54,44% e 62,8%, os alinhamentos esperados e a decisão de Pequim em cada continuação. A publicação só ocorre na primeira. Nenhuma raiz recebe probabilidade, país ou classificação de estabilidade.

### Inventário e avaliação dos recursos

| Resultado e função | Recurso | Status | Evidência e recomendação |
|---|---|---|---|
| Decisões políticas, base da adoção | Intuição verbal e interpretação substantiva | PRESENT | Linhas 107–117 e A.1 distinguem exigência, falha e execução. Preservar a Figura 1. |
| Adoção e lucro, identidades gerais | Condição interpretável | PRESENT | Linhas 119–127 e A.2. O contraexemplo A.5 delimita a inferência sobre lucro. |
| Expansão e dissuasão, proposição central | Domínio | PRESENT | Linhas 131–141 e A.3. A equivalência comercial é condicional às hipóteses da proposição. |
| Expansão e dissuasão | Exemplo trabalhado | PARTIAL | Tabela 1 e A.5 mostram coexistência. O complemento distingue a contribuição da resposta política. |
| Financiamento e interesse americano | Estática comparativa | PRESENT | Linhas 147–163 e A.4. Explicitar a conjunção dos critérios. |
| Preferências e multiplicidade | Diagrama de regiões | PARTIAL | Tabela 1 e linha 165 dão pontos. A figura proposta esclarece a volta à retenção. |
| Proposição e exemplos | Tabela de margens | LOW_BENEFIT | A.5 já registra folgas e robustez local. Para o novo caso bastam os limites da prova. |
| Conjunto dos resultados | Localização da prova | PRESENT | A.1–A.6 seguem a ordem do argumento. Acrescentar remissão a A.4 na linha 163. |
