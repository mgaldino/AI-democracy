# Auditoria independente da renda nacional e da escolha bilateral de abertura

**Parecer analítico de 15/12/2026.** Os dois ganhos da líder caem estritamente com o peso comum da renda nas condições da proposição. Também caem quando aumenta apenas o peso da líder. A demonstração requer que o ramo de treino relevante esteja ativo já com o caixa inicial. O nível abaixo do qual a líder publica depende da ação da seguidora e pode não haver publicação sequer com peso zero.

Conferi a [nota](../model/ia_china_rendas.md) e as [tabelas sintéticas](2026-12-15_china-rendas-resultados.md) sem editar a implementação nem executar a simulação. A análise combina o subjogo simultâneo de preços da [auditoria da competição](2026-12-15_auditoria-china-tarefas.md) e um jogo bilateral de contratos para uma janela. Não identifiquei erro crítico nas condições de equilíbrio do jogo com a seleção declarada.

## Renda, contratos e transferências

**Renda.** A soma do valor privado e do desembolso líquido do Tesouro, descontado o caixa inicial, dá $Y_i=\pi_i+I_i$. A transferência é interna e não pode ser subtraída de novo. Para que essa expressão represente o ganho da sociedade, a receita deve vir de não residentes, o retorno de $2I_i$ deve ser produto adicional cujo custo é $I_i$, e a diferença de capacidade deve valer por motivos distintos da renda. O custo fiscal é contado em unidades do objetivo do governo, separado do desembolso. Com vendas domésticas, troca de rendas entre residentes ou uso da posição estratégica como medida dos mesmos lucros, o exercício teria de mudar.

**Aceitação.** A recusa de uma firma muda somente sua própria autorização de divulgação. Dada a publicação efetiva da outra, o piso é a diferença de receita entre recusar e aceitar, porque o valor privado é estritamente crescente no caixa e o benefício complementar é nulo. As quatro exigências relevantes são $R_L$ contra retenção e $R_m$ contra publicação para a líder, $R_S$ contra retenção e zero contra publicação para a seguidora. A garantia contingente faz da aceitação uma melhor resposta contra qualquer ação adversária, com desempate a favor da aceitação. A reação fiscal da rival à recusa não altera a receita corrente da firma que recusou.

**Escolha de pagamentos.** A transferência só altera o investimento próprio e o custo fiscal em cada contingência. Escolher o ótimo ponto a ponto é uma melhor resposta para qualquer distribuição das ações rivais. Isso justifica selecionar a programação ótima inclusive em contingências não alcançadas. O simples requisito de Nash antes da publicação, sem a seleção, não obriga a otimizar um pagamento em uma contingência de probabilidade zero. Também seria diferente permitir ofertas que não garantem participação ex post. A tabela de melhores respostas se aplica ao jogo e à seleção especificados.

**Máximo global.** Com caixa $x$ antes da transferência e parâmetros $k,\lambda$, a condição interior no ramo ativo é $(s-k\lambda)(x+s)=k\beta$. A raiz positiva coincide com a da nota. No ramo de conservação é $s=k\lambda$. Cada ramo é côncavo até o teto e cai depois dele. Comparar os dois máximos truncados e o piso cobre caixa zero, teto já alcançado e piso acima do gasto útil. A regra do menor gasto fixa os empates. No domínio da proposição o objetivo relevante é estritamente côncavo pelo custo fiscal e o ótimo é único.

## Os quatro desvios unilaterais

**Tabela 1. Componentes dos ganhos de abrir.** Cada linha subtrai o valor de reter do valor de publicar, mantendo a ação da contraparte. Os investimentos reagem pelos pagamentos contingentes.

| País e comparação | Queda do avanço rival | Base cedida | Renda externa perdida, ponderada | Custo de financiamento próprio líquido |
|---|---:|---:|---:|---:|
| Líder, OF contra FF | $D_S$ | $d$ | $\lambda_L R_L$ | $K_L$ |
| Seguidora, FO contra FF | $D_L$ | 0 | $\lambda_S R_S$ | $K_S$ |
| Líder, OO contra FO | $D'_S$ | $d$ | $\lambda_L R_m$ | $K'_L$ |
| Seguidora, OO contra OF | $z_L(I_L^{OF})-z_L(I_L^{OO})$ | 0 | 0 | 0 |

O ganho é a primeira parcela menos as três seguintes. Sob OF e OO, os pagamentos próprios da seguidora são idênticos, mas o piso da líder pode cair. Como o objetivo da líder para o gasto permanece o mesmo e se relaxa uma restrição inferior, o menor gasto ótimo não aumenta. Logo $b'\ge0$. A igualdade depende do efeito sobre o progresso, não da mera redundância tecnológica. Sob FO e OO, por sua vez, o piso da seguidora passa de $R_S$ a zero. Ignorar essa diferença poderia inverter o sinal de $a'$.

Em qualquer comparação com perda de licença $R$, escreva o gasto sob abertura como $R+y$. Reter pagando $y$ replica o caixa e poupa $(R^2+2Ry)/(2k)$. Essa é uma alternativa factível, logo $K\ge R^2/(2k)$. Para a quantidade, denote por $f(y)$ o objetivo próprio fechado sem a receita direta. As escolhas fechada e aberta maximizam $f(y)$ e $f(y)-(R^2+2Ry)/(2k)$ no mesmo conjunto $y\ge0$. Somar as duas desigualdades de preferência revelada dá $R(y_F-y_O)\ge0$. Com $R=0$ os problemas coincidem. Assim $I_S^{FO}\le I_S^{FF}$ mesmo com um piso tecnológico e $I_S^{OO}=I_S^{OF}$. Segue $D'_S\le D_S$, o que confirma o teste suficiente de fechamento.

Conferi as quatro interseções de melhores respostas puras. A retenção em empate contra ação pura explica as desigualdades estritas para publicar. Para uma rival que mistura, a condição de indiferença é a média ponderada dos dois ganhos. Num ciclo estrito, as probabilidades de publicação da líder e da seguidora são, respectivamente, $b/(b-b')$ e $a/(a-a')$. Os casos com empate não se esgotam nessa fórmula. A verificação da mistura é algébrica e as configurações tabuladas têm soluções puras.

## Prova independente do corte

Para uma ação rival fixa, a perda de licença da líder é $R_L$ ou $R_m$, estritamente positiva pois $M,d>0$. O efeito direto no ganho de abrir de elevar $\lambda_L$ em $\Delta>0$ é $-R\Delta$. Os demais dois efeitos não o compensam no domínio ativo.

1. O termo de financiamento $K$ é diferença de dois máximos com escolhas únicas, conjuntos independentes de $\lambda_L$ e derivada parcial da função objetivo igual ao investimento. Basta restringir o gasto ao intervalo compacto entre o piso e o maior entre o piso e a folga até o teto. Pelo envelope, $\partial K/\partial\lambda_L=I_F-I_O\ge0$ pela comparação anterior. O teto não invalida a derivada no parâmetro.
2. Para a seguidora sem piso, antes de atingir o teto o investimento $T$ satisfaz $T-k\beta/T=x+k\lambda_S$. Assim $\partial\ln T/\partial\lambda_S=k/\sqrt{(x+k\lambda_S)^2+4k\beta}$. A resposta é menor com mais caixa. A alternativa com mais caixa atinge o teto primeiro, quando sua resposta se anula. Por continuidade nas quinas, $\ln T(w_S+R_S)-\ln T(w_S)$ não cresce. Já a diferença de progresso contra publicação é $\beta[\ln(\min\{\bar I,w_S+R_S\}/T(w_S))]_+$, também não crescente.

Conclui-se que cada ganho da líder cai ao menos $R\Delta$ tanto na variação unilateral de seu peso quanto na variação comum. Os ganhos são contínuos e tendem a menos infinito. Um ganho inicialmente positivo possui uma única raiz positiva, e os demais têm corte de retenção zero. O maior dos dois cortes é o relevante para fechar em ambas as respostas. Se apenas o peso da seguidora aumentar, a conclusão disponível é fraca. Quando o investimento sem licenças e sem apoio não alcança a base, é preciso rever a comparação da reação proporcional da seguidora.

## Complementaridade e escopo

Um salto comercial $J$ na tarefa indispensável preserva a ordenação, pois $v(q)=q+J\mathbf1\{q\ge q^*\}$ é estritamente crescente. Subtrair a opção pública em unidades comerciais mantém as fórmulas de demanda com as diferenças de $v$. A cópia e o treino continuam em unidades técnicas, portanto o termo estratégico cedido é $q_L-q_S$. O salto só é automaticamente comum quando a cópia antiga já alcança o limiar. A aplicação pressupõe que o bônus seja multiplicado pela mesma disposição a pagar que as demais tarefas. É uma representação reduzida de complementaridade, sem demonstração de substituição integral do trabalho humano.

## Conferência dos exemplos da seção 6

Na primeira janela, os EUA lideram. Para eles FF supera OF e FO supera OO. A China prefere FO a FF e OO a OF. Portanto FO é estrito. A China termina com 18,697258 contra 17,891114, e a tecnologia pública continua em 9. O contrafactual FF deixaria os EUA à frente. Na segunda janela a ordem dos países se inverte. A China prefere FF a OF e FO a OO, com diferenças positivas de 9,787016 e 2,214275. Os EUA preferem FF a FO, logo FF é estrito. Os níveis após o segundo treino partem das capacidades da primeira publicação seguidas da inovação, e o estoque não recebe antecipadamente os pesos dessa inovação. Os governos de uma janela não atribuem valor de continuação ao perfil da janela seguinte. Não há aqui uma prova de solução intertemporal para um governante duradouro.

No exercício de isolamento, sem reação fiscal americana, a China investe no teto e o piso de 8 custa 0,32. A vantagem de abrir é $4\ln2-1-0{,}32-8\lambda$, consistente com o corte 0,181574. Com reação e $\kappa_S=0{,}1$, substituindo os investimentos ótimos, a vantagem é $4\ln(T(2)/T(1))-1-0{,}32-8\lambda$. A raiz tabulada 0,090932 é do ganho contra retenção. A tabela confirma que em 0,10 os dois ganhos já são estritamente negativos. Com $\kappa_S=1$, ambos são negativos em zero. Esses testes não identificam pesos empíricos de renda.

**Formalização eventual.** A aritmética dos quatro desvios e as desigualdades por preferência revelada são candidatas simples para Lean. A derivada de $\ln T$, a comparação nas quinas e o argumento do envelope exigem formalizar o domínio ativo e a unicidade. Nenhuma prova em Lean foi executada.

**Tabela 2. Arquivos conferidos após a inclusão da seção 6.**

| Arquivo | SHA-256 |
|---|---|
| model/ia_china_rendas.md | `60e3700df63691ff77c41e4a3d641d105efe2c6235d63391ddc9c006f1a98893` |
| quality_reports/2026-12-15_china-rendas-resultados.md | `0fc37bdcb74293acd2e8ac27ef4b3c454746d613318a8ff456f111dd2dd4b7cf` |
