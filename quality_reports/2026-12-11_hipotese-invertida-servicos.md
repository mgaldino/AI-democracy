# Hipótese invertida: trabalhadores de serviços se organizam menos

**Data**: 2026-12-11
**Origem**: decisão 3.3 do plano de portfólio (`../../quality_reports/plans/2026-12-10_plano-prioridades-portfolio.md`)
**Objeto**: o esboço de 23/11/2026, `model/mudanca_estrutural_ia_democracia.tex`

## Decisão do autor

Nas palavras do autor (11/12/2026): "Nem eu acredito que em serviços eles se organizam mais. A hipótese tem de ser a oposta no modelo. E extrair as consequências disso."

### Decisão: capacidade de organização por setor
- **Escolha**: $b_S < b_A$. Na notação do esboço, $b_j = d_j^2/c_j$ é a capacidade política por trabalhador do setor $j$: quanto a ação coordenada pesa no cálculo do governo ($d_j$) relativamente ao custo de coordenar ($c_j$). Por trabalhador, os serviços pesam menos ou custam mais.
- **Alternativas descartadas**:
  - $b_S > b_A$ (esboço de 23/11, com $b_S = 6$ e $b_0 = 1$): descartada porque o autor não acredita nela e porque o teste com dados dos EUA vai contra (correlação de postos de −0,336 entre elasticidade de gasto e filiação sindical em 2012; com a organização observada, a inversão de regime aparece em uma única combinação).
  - Linha de maio (choques concorrentes ou sequenciais): não escolhida para a retomada.
  - Organização do trabalho em serviços como pergunta principal, em modelo novo: o autor preferiu inverter a hipótese no modelo existente. Leitura do agente, a confirmar: a organização do trabalho relacional volta como estática comparativa em $b_S$ (consequência 3).

## Consequências preliminares

Derivadas pelo agente em 11/12/2026 a partir das equações do esboço e conferidas numericamente (`model/verificar_hipotese_invertida.py`, rodar com `python3 -I`). Não houve verificação independente, e o script ainda não passou pela revisão com `review-python` que o `CLAUDE.md` do projeto exige. Notação do esboço: $s$ é a parcela do emprego em serviços, $H$ a demanda homotética, $N$ a não homotética, $M = (1-s)b_A + s\,b_S$ a capacidade da federação, $\tau = G^2/(2V)$ o limiar acima do qual as eleições são preservadas, $b_A(a) = b_0(1-\rho a)^2$.

1. **Sinal do efeito de composição.** Pela equação (gap) do esboço, $M_N - M_H = (s_N - s_H)(b_S - b_A(a))$. Como $s_N > s_H$ para $a > 0$, com $b_S < b_A(a)$ vale $M_N < M_H$: quanto mais a renda gerada pela IA vai para serviços, menor a capacidade de defender as eleições. A ordenação vale enquanto $b_A(a) > b_S$, isto é, para $a < a^* = (1-\sqrt{b_S/b_0})/\rho$. Se $a^* < 1$, para choques maiores a ordem se inverte de novo, porque quem fica no setor automatizado perdeu mais influência do que tem quem está nos serviços.

2. **Não há inversão local de sinal.** Na origem, $M'_\eta(0) = (b_S - b_0)\,s'_\eta(0) - 2\rho(1-s_0)b_0$. Com $b_S < b_0$, os dois termos são negativos: o choque reduz a capacidade nos dois cenários desde o início, mais depressa sob demanda não homotética. A seção 3 do esboço ("Duas condições de inversão") perde o objeto. No lugar dela entra uma ordenação: o choque crítico que leva à restrição é menor sob demanda não homotética.

3. **Longo prazo.** Quando $a \to 1$, $M \to b_S$ nos dois cenários. Se $b_S < \tau$, um choque grande o bastante leva à restrição qualquer que seja a demanda, e a demanda decide só quando isso acontece. O destino de longo prazo depende da capacidade de organização dos serviços. As instituições do trabalho relacional (organização por profissão, direitos que acompanham o trabalhador, encaminhamento de vagas; no modelo, $c_S$ menor ou $d_S$ maior) passam a ser a alavanca. Aqui entram `notes/trabalho_relacional_gorz_acao_coletiva.md` e `model/ia_autoria_e_interesses_comuns.md`.

4. **Peso do canal da demanda.** Na calibração do esboço com os $b$ trocados ($b_0 = 6$, $b_S = 1$; $s_0 = 0{,}25$, $\sigma = 0{,}6$, $\rho = 0{,}5$, $\eta_N = 6$), $M'_H(0) \approx -4{,}87$ e $M'_N(0) \approx -5{,}50$. O termo da perda de influência de quem fica no setor automatizado ($-2\rho(1-s_0)b_0 = -4{,}5$) responde pela maior parte. Com $\rho = 0$, toda a queda vem da composição: $M'_H(0) = -0{,}375$ e $M'_N(0) = -1{,}0$ ($s'_H(0) = 0{,}075$, $s'_N(0) = 0{,}2$). O mecanismo próprio do paper, o efeito-renda via demanda não homotética, pesa mais quando a IA não reduz por si a influência de quem fica no setor automatizado. $\rho$ vira um parâmetro empírico central.

5. **Faixa de decisões divergentes.** A calibração original não serve: com $b_0 = 1$ e $b_S < 1$, $M_0 < 1 < \tau = 2{,}22$, e a democracia já estaria restrita no ponto de partida. Com $b_0 = 6$, $b_S = 1$ e $\tau = 3{,}5$, a restrição começa em $a \approx 0{,}278$ sob demanda homotética e em $a \approx 0{,}247$ sob não homotética; para choques entre esses valores, só a economia com demanda não homotética restringe. Diferentemente do esboço original, a ordenação $M_N < M_H$ não depende de uma janela estreita de $b_S$: vale para qualquer $b_S < b_A(a)$. A largura da faixa depende dos parâmetros.

6. **Dados.** O teste de 23/11 (`quality_reports/2026-11-23_crossing_servicos_empirico/resultados.md`) passa a ser coerente com a hipótese: os serviços cujo gasto mais cresce com a renda têm filiação sindical menor (correlação de postos de −0,336 em 2012; correlação de Pearson ponderada pelo emprego de −0,048). Ressalva: filiação sindical não mede capacidade de defender eleições. O resultado sugere uma extensão: $b_S$ cai à medida que a composição dentro dos serviços se desloca para os de maior elasticidade de gasto.

7. **Novidade.** "Trabalhadores que migram para setores menos organizados enfraquecem o trabalho organizado" está perto da literatura sobre desindustrialização e declínio sindical (por exemplo, o trilema da economia de serviços de Iversen e Wren, 1998, *World Politics*). A contribuição tem de vir do que é específico: o canal é o efeito-renda da IA (demanda não homotética), e não a substituição; o desfecho é o regime (restrição da competição eleitoral), e não salários ou políticas; a alavanca é a organização do trabalho relacional. O `literature-gap` sobre a página da afirmação central deve testar isso.

## O que falta

- Rederivar as seções 3 e 4 do esboço com $b_S < b_A$; enunciar proposições (ordenação de $M_N$ e $M_H$, choque crítico, limite de longo prazo, estática comparativa em $b_S$ e $\rho$); recalibrar o exemplo; verificação independente.
- O trabalho de 23/11 continua fora do git. Commitar num branch, com tag, antes de editar o esboço.
