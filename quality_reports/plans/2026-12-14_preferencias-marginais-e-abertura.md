# IA e preferência das elites pelo regime

## Decisão do autor em 14/12/2026

Iniciar em paralelo e separadamente os modelos de mobilidade e de abertura. O autor acrescentou uma condição substantiva ao [esboço inicial](2026-12-14_mobilidade-e-pesos-abertos.md).

> Um aspecto importante é que IA muda a preferência das elites por democracia ou autocracia na margem, tudo o mais constante.

## O que comparar

Considere a mesma elite $e$ sob as duas instituições. Seja $a$ a exposição à IA e $z$ o conjunto das demais primitivas, incluindo os custos políticos e as instituições fiscais de cada regime. Escreva $V_e(r\mid a,z)$ para o valor que a elite obtém depois das escolhas de equilíbrio condicionais ao regime $r$. A unidade de medida precisa ser a mesma nas duas situações.

$$
\Delta_e(a;z)=V_e(D\mid a,z)-V_e(A\mid a,z).
$$

O objeto principal é a variação em $\Delta_e$ quando muda apenas $a$. Se a solução for suave, interessa a derivada parcial. Em mudanças discretas, comparar os dois valores de $\Delta_e$ e descrever os limites laterais. Um aumento de $\Delta_e$ pode reduzir a preferência pela autocracia sem tornar a democracia preferida. O sinal do nível informa a ordenação da elite. A instituição que prevalece depende ainda de quem tem poder de escolha.

Manter fixas as primitivas permite que preços, tributos e adoção reajam quando o modelo os endogeneíza. Comparar um país produtor com um importador exige primeiro fazer a comparação dentro de cada país. Uma diferença nos níveis dos dois países não identifica o efeito da IA. Distinguir também o aumento de exposição à IA da melhora de uma alternativa aberta, mantendo a tecnologia fechada disponível. O exemplo do esboço inicial variou apenas a segunda margem.

## Divisão do trabalho

| Frente | Pergunta | O que toma como dado | Entrega |
|---|---|---|---|
| A | Como o acesso revogável e a propriedade das rendas afetam a preferência de regime? | Oferta tecnológica externa | Preferências, condições de sinal e testes sobre a incidência fiscal |
| B | Quando vale a pena para uma autocracia sustentar a publicação de pesos? | Demanda externa e avanço da fronteira | Regra de publicação e trajetória das versões disponíveis |

As duas especificações são propostas de pesquisa. O controle político pode afetar a decisão de publicar pesos dentro de uma autocracia. Esse cálculo, por si só, não fornece a preferência da elite chinesa entre regimes.

## Objetivos da abertura escolhidos pelo autor em 14/12/2026

O autor isolou dois objetivos chineses em uma escolha multifatorial. Primeiro, reduzir as rendas de monopólio das empresas americanas para limitar seu reinvestimento e desacelerar o avanço da fronteira enquanto a China desenvolve uma alternativa às unidades de processamento gráfico (GPUs) da Nvidia. Segundo, reduzir o poder de coerção econômica dos EUA sobre terceiros países. São hipóteses para o jogo.

### Primeira tradução proposta para discussão

Separar a firma americana que precifica e investe do governo americano que pode condicionar o acesso. A China escolhe entre oferecer um serviço fechado e publicar pesos que o importador consegue operar. O novo objetivo permite que uma cópia útil afete preços mesmo sem adoção.

**Preço.** Imagine primeiro uma venda sem disputa política. O Brasil prefere a tecnologia americana, mas pode usar a alternativa chinesa se a oferta for ruim. Seja $v$ o valor bruto do serviço americano para o comprador, $c$ o custo de servi-lo e $b_s$ a melhor alternativa líquida, inclusive a possibilidade de recusar os dois serviços. A estratégia chinesa é $s\in\{F,O\}$, serviço fechado ou pesos abertos. Se $b_F<b_O<v-c$, a firma americana faz uma oferta única individual, conhece esses valores e o comprador aceita em empate, então $p_s=v-b_s$ e $\pi_s=v-c-b_s$. A venda permanece americana. A queda de lucro é $b_O-b_F$. A desigualdade entre as opções é hipótese a derivar considerando preço, defasagem, custo de computação e possibilidade de suspensão.

**Investimento.** Mantenha fixo o investimento desejado $I^*$, ótimo único de um retorno líquido estritamente côncavo. Com recursos externos limitados a $L$ e lucro disponível para reinvestimento, $I_s=\min\{I^*,L+\pi_s\}$. A queda de lucro reduz o investimento se e somente se $L+\pi_O<I^*$. O limite pode passar a ser vinculante apenas após a abertura. Se a competição também afeta os incentivos, comparar o lucro futuro com inovação ao de permanecer na tecnologia atual. Uma redução igual dos dois lucros futuros deixaria esse prêmio inalterado.

**Coerção.** Em outro exercício, após um pagamento irrecuperável, o país compara ceder a uma demanda política ou perder o acesso. Se o valor de continuar for $v$ e o de migrar for $b_s$, a perda evitada por ceder é $v-b_s$. A alternativa deve permanecer operacional após a ameaça. A ameaça precisa ser crível. Num jogo único, antecipar a coerção pode mudar a disposição inicial a pagar. Evitar somar a renda integral da primeira conta à concessão máxima da segunda como se fossem excedentes independentes.

**Corrida tecnológica.** Comparar a distância até a fronteira quando a alternativa chinesa de hardware se tornar operacional, com e sem abertura. Desacelerar a fronteira pode reduzir o atraso relativo mesmo sem alcançar a liderança. Se a abertura também sacrifica recursos para inovação chinesa, comparar os efeitos nos dois países. Evitar computar a mesma perda americana duas vezes, como lucro perdido e como atraso. Testar se a execução dos pesos abertos gera demanda por hardware ou nuvem americanos.

### Leituras consultadas em 14/12/2026

- [Schumpeter, Capitalism, Socialism and Democracy, cap. VIII, início e nota 1](https://eet.pixel-online.org/files/etranslation/original/Schumpeter%2C%20Capitalism%2C%20Socialism%20and%20Democracy.pdf?orgid=145#page=110). O uso de superlucros para financiar investimentos é uma possibilidade discutida explicitamente.
- [Hall e Lerner, The Financing of R&D and Innovation](https://www.nber.org/papers/w15325). Preferência por recursos próprios e restrição financeira vinculante são hipóteses distintas.
- [Aghion et al., Competition and Innovation](https://www.nber.org/papers/w9269). Competição e retorno incremental de inovar. O efeito sobre o esforço pode ter ambos os sinais.

## Sequência M1–M5 aprovada pelo autor em 14/12/2026

O autor incluiu o financiamento estatal chinês da abertura como peça central. A perda de receitas privadas pode reduzir o investimento necessário para alcançar os EUA. O jogo precisa permitir comparar abertura sem financiamento, abertura financiada e fechamento. A diferença tecnológica deve ser determinada em equilíbrio.

| Etapa | Conteúdo | Situação |
|---|---|---|
| M1 | Preços, financiamento e reinvestimento | [M1 e M2](../../model/ia_china_m1_m2_financiamento.md) resolvidos com contratos condicionais |
| M2 | Hardware, subsídio ótimo, paridade | Log como base e Box–Cox como generalização |
| M3 | Coerção econômica | [M3](../../model/ia_china_m3_coercao.md) com compradora privada, governo e preço antecipado |
| M4 | Controle da informação | [Valor do cargo e controle social](../../model/ia_china_m4_controle.md) |
| M5 | Dinâmica de abertura e distância tecnológica | [Proposta de equilíbrio](../../model/ia_china_m5_dinamica.md) e [contrato do jogo](../../model/ia_china_m5_contrato.md) |

## Tecnologia escolhida em 15/12/2026

Decisão do autor comunicada pela conversa lateral.

> De acordo. Vamos usar a logarítmica como baseline e a Box-Cox como generalização.

$H$ mede computação efetiva por dólar na China relativa aos EUA. Uma eficiência menor exige mais unidades, mais tempo ou ambos para o mesmo treinamento. A janela é comum até M4. A curvatura é $\nu$ para reservar $\rho$ à probabilidade de disputa. A capacidade da nova geração é um nível. Em M5 será preciso distinguir a melhor geração de cada país da versão que o governo escolhe divulgar. Usar diferenças de níveis ao dinamizar, sem adicionar o mesmo nível de log em períodos sucessivos. Com zero treinamento, preservar a capacidade anterior. O exemplo comum usa computação positiva.

A figura 3 de [Ruan et al.](https://arxiv.org/html/2405.10938v1#S3) dá motivação para a forma funcional dentro de famílias comparáveis. A [lei de escala de Kaplan et al.](https://openai.com/index/scaling-laws-for-neural-language-models/) trata da perda do modelo. Consultas em 15/12/2026. Os exercícios exploratórios da conversa lateral com [ECI](https://epoch.ai/data/eci_scores.csv), [modelos](https://epoch.ai/data/benchmarked_models.csv) e gastos em pesquisa e desenvolvimento não foram usados nas contas nem para estimar $\beta$. Se passarem ao paper, obter instantâneos datados, separar gasto anual de computação de treino, verificar a junção por grupo, as imputações e a sensibilidade a famílias e datas, com revisão independente antes da execução.

## Estado

### Adoção privada e alinhamento continuado • 16/12/2026

**Decisão do autor.** Estudar a influência sobre uma sequência de decisões diplomáticas, admitindo divergências pontuais. Endogeneizar a perda brasileira e a margem americana em risco a partir da mesma adoção privada. O exercício anterior de restrição de exportações fica como alternativa estreita. Aqui não é necessário que o corte impeça fisicamente a atividade em disputa.

**Proposta analítica.** Uma massa unitária de empresas atomísticas escolhe a tecnologia antes da relação diplomática repetida. A base instalada permanece fixa nessa relação. Em cada regime de pesos chineses $j\in\{F,O\}$, a vantagem privada por rodada do serviço americano sem interrupção é $b_j-x$, com $x$ uniforme em $[0,1]$. A perda por suspensão temporária é $\ell_j$ por cliente, a margem americana perdida é $m$ por cliente. Assim $L_j(n)=n\ell_j$ e $r(n)=nm$. Preços dados. Supor $0<\ell_j<b_j<1$, $\ell_j\le c$ e $\ell_j^2<c$ para isolar o ramo interior.

**Solução condicional.** Na relação coercitiva, o Brasil escolhe alinhamento adicional $a$ a custo $ca^2/2$. Um sinal público ruim ocorre com probabilidade $1-a$ e leva à suspensão por uma rodada. Depois de uma suspensão prevista, volta-se à mesma relação. Se os EUA deixam de executar a suspensão, a continuação é a relação comercial sem coerção, também um equilíbrio. O alinhamento ótimo é $a=n\ell_j/c$. Os EUA recebem $\beta a$ e perdem $nm$ por suspensão. A restrição de incentivo $\delta[\beta a-(1-a)nm]/(1-\delta)\ge nm$ equivale, para $n>0$, a $n\ge \bar n_j=c/(\delta\ell_j)-\beta/m$. A adoção antecipando coerção é $n_j^C=(b_j-\ell_j)/(1-\ell_j^2/c)$ e requer $n_j^C\ge\bar n_j$. Sem coerção $n_j^N=b_j$. Se $b_j<\bar n_j$, nem a maior base de clientes admissível sustenta essa ameaça. Com $n_F^C\ge\bar n_F$, $b_O<\bar n_O$ e $b_O>n_F^C$, a passagem de coerção com pesos fechados para comércio sem coerção com pesos abertos eleva a adoção americana e reduz o alinhamento. Não há unicidade. A continuação sem coerção permanece possível nos dois regimes.

**Exemplo sintético, contas manuais.** $c=0{,}5$, $\delta=0{,}8$, $\beta=0{,}5$, $m=1$. Em F, $b_F=0{,}90$ e $\ell_F=0{,}50$ dão $n_F^C=0{,}80$, $\bar n_F=0{,}75$, $a_F=0{,}80$, $L_F=0{,}40$ e $r_F=0{,}80$. Em O, $b_O=0{,}85$ e $\ell_O=0{,}45$ dão $\bar n_O=8/9>0{,}85$, $n_O^N=0{,}85$, $a_O=0$, $L_O=0{,}3825$ e $r_O=0{,}85$. Verificação da condição americana na forma $\delta a(\beta+r)\ge r$ em F, $0{,}832>0{,}80$, e em O, mesmo sob alinhamento hipotético $0{,}765$ na base máxima, $0{,}8262<0{,}85$. Se ambos seguirem a continuação sem coerção, a adoção cai de $0{,}90$ para $0{,}85$. Sem calibração, simulação ou revisão independente.

**Questão em aberto.** Estudar qual continuação se coordena antes da adoção e se é robusta à renegociação. Não presumir que os EUA conseguem se comprometer antecipadamente com a continuação preferida. Manter separada a questão da eleição futura. A margem e a vantagem privada ainda precisam ser vinculadas aos contratos comerciais e à disponibilidade efetiva da alternativa chinesa.

### Dependência tecnológica e credibilidade do corte • 16/12/2026

**Decisão do autor.** A orientação do futuro governo americano depende de uma eleição cujo resultado o governante atual, as empresas de IA e os compradores desconhecem. Não tratar o governante atual como alguém que conhece privadamente o tipo do sucessor. Deixar a eleição para depois. Resolver primeiro um governo americano de preferências conhecidas e incerteza sobre a resposta do Brasil. Explicar o incentivo americano a interromper o serviço depois de uma recusa, quando os investimentos específicos brasileiros já foram feitos.

**Proposta analítica para discussão.** Isolar uma exigência de redução de exportações brasileiras à China. Se o serviço americano for insumo da atividade exportadora, sua suspensão pode realizar parte do objetivo dos EUA mesmo sob recusa. Comparar esse efeito com a margem americana ainda em risco e os custos de suspender. Verificar também se os EUA manteriam o serviço após uma concessão. Com custo político brasileiro privado, comparar uma exigência segura e uma mais ambiciosa, sujeita a recusa. A adoção privada anterior depende do risco de corte resultante. Esse canal se limita a disputas nas quais a interrupção interfere no resultado desejado pelos EUA. Não explica, por si, represálias em temas independentes da tecnologia.

### Coerção internacional, estoque e fluxo • 16/12/2026

**Decisão do autor.** Prosseguir com dois períodos. Os EUA procuram restringir hoje a disseminação da tecnologia chinesa para preservar a capacidade de obter concessões de terceiros amanhã. Derivar a diferença de eficácia da fiscalização a partir da necessidade de acesso recorrente à API e da possibilidade de executar localmente os pesos já obtidos. Manter os dois casos comerciais em discussão, inclusive aquele em que a abertura pela seguidora não reduz a renda americana. Comparar financiar o mesmo modelo fechado e aberto.

**Extensão indicada pelo autor, fora do modelo atual.** Impedir a difusão de uma geração nova pode custar menos aos EUA do que retirar de uso cópias já distribuídas. No exemplo hipotético, restringir a distribuição pelo Hugging Face deslocaria os novos lançamentos para plataformas menos conhecidas. A dificuldade de encontrá-las e o receio de cópias falsas com software malicioso poderiam reduzir a adoção mesmo sem um bloqueio completo. Não se investiga agora a escolha de plataforma nem o custo de retirar instalações locais.

**Proposta para discussão.** Na primeira data, uma parcela da atividade pode obter os pesos antes de as restrições entrarem em vigor. A restrição adotada hoje persiste durante a disputa e atinge a mesma fração de quem ainda precisa de acesso externo nas duas modalidades. Na segunda data, o uso anterior da API não preserva o serviço, enquanto a instalação local utilizável preserva a geração recebida. Distinguir a capacidade técnica da cópia pública da parcela da atividade que consegue operá-la. Sem instalação prévia, essa diferença desaparece. É uma hipótese de sequência a avaliar, sem decisão do autor sobre a cronologia ou a função de custo.

### Demanda por licenças e competição em preços • 15/12/2026

**Decisão do autor.** A convexidade do valor comercial basta para investigar a abertura dos pesos. A pergunta imediata é como mudam preços, receitas e perdas ao publicar quando a distância técnica entre as firmas é a mesma em diferentes níveis de automação. Começar pelas [seções 1–3 da nota sobre tarefas](../../model/ia_china_tarefas.md). A [seção 5 da nota bilateral](../../model/ia_china_rendas.md) distingue capacidade técnica e valor comercial. O bônus $J$ daquela seção fica descartado. As notas, os scripts e os resultados numéricos anteriores ainda usam a demanda linear. A formulação abaixo foi discutida analiticamente, sem nova simulação, calibração ou prova em Lean.

**Uma atividade representativa.** A holding precisa de dez balanços no exemplo de quantidade fixa. Cada balanço exige todas as tarefas. A prestadora compra a licença enquanto resta trabalho especializado que a holding não consegue internalizar nas mesmas condições. Com automação completa, a holding pode contratar diretamente a IA. O trabalhador individual pode ser substituído por outro equivalente. O mercado de trabalho e o de prestação do serviço são competitivos. A competição entre produtores de IA permanece diferenciada pela capacidade.

- **A. Substituição.** Cada tarefa automatizada economiza $w>0$ por unidade de serviço. Com quantidade fixa e tarefas de mesmo custo, cada tarefa adicional tem o mesmo valor.
- **C. Desintermediação.** A identidade do comprador muda na automação completa. A competição entre prestadoras elimina a renda de intermediação. Com repasse integral e licença por cliente final, a mudança por si só não acrescenta um prêmio à última tarefa.
- **B. Escala.** O custo marginal menor permite consumir mais quando a demanda responde ao preço. Cada nova tarefa economiza trabalho em um volume maior de serviços. O emprego durante a automação parcial pode subir ou cair. Não precisamos determinar seu sinal para resolver os preços das licenças.

**Hipóteses para a derivação.** Uma licença de preço fixo $p_i$ por cliente final, adquirida diretamente ou pela prestadora para esse cliente. O cliente paga a taxa fixa e o custo marginal das unidades consumidas, com repasse integral. Uma licença que permite revenda ilimitada a muitos clientes exigiria outra demanda. Usar excedente do consumidor com utilidade quase linear. Preservar os tipos de escala $\theta$ uniformes em $[0,1]$ e a massa $M$ de compradores da nota de preços.

A capacidade técnica $q\in[0,n]$ mede as tarefas aninhadas automatizadas, com extensão contínua para as derivadas. A automação se completa em $n$. A demanda de um cliente de escala unitária é $D(c)$, com elasticidade em valor absoluto $\varepsilon\geq0$, escala $K>0$ e custo residual de execução $c_0>0$.

$$
c(q)=c_0+w(n-q),\qquad D(c)=Kc^{-\varepsilon},\qquad
v(q)=\int_{c(q)}^{c(0)}D(x)\,dx.
$$

Com a melhor cópia pública gratuita $P_j$ após a decisão de publicar e $q_i\geq P_j$, o ganho líquido de escolher a licença $i$ é $\theta[v(q_i)-v(P_j)]-p_i$. A integral já inclui a economia no consumo original e o benefício líquido da expansão. A cópia rende ganho diferencial zero. A capacidade técnica continua a reger cópia, treino e posição estratégica. Usar $v$ nas comparações comerciais.

$$
v'(q)=wD(c(q)),\qquad v''(q)=\varepsilon K w^2 c(q)^{-\varepsilon-1}.
$$

Com $\varepsilon=0$, a disposição a pagar é $\theta Kw(q_i-P_j)$, igual à demanda anterior sob $Kw=1$. Com $\varepsilon>0$, $v$ é estritamente convexa. Para $d>0$ fixo, $v(q+d)-v(q)$ cresce com $q$ até $q+d=n$. Isso ainda não determina as perdas de receita ao publicar nem o incentivo político. Ao comparar elasticidades, manter a mesma quantidade de referência a um preço comum. Os casos $\varepsilon=1,2$ são ilustrações possíveis. A evolução de $q$ além de $n$ fica em aberto.

**Alternativas descartadas.** Evitar setores e distribuições de limiares porque acrescentariam hipóteses de agregação. Manter a complementaridade de tarefas de Gans e Goldfarb, *O-Ring Automation* (NBER 34639, pp. 3–7 e 15–17, cópia local em ~/Downloads/w34639.pdf). A barganha bilateral do artigo pressupõe uma dificuldade de substituição do trabalhador que o autor não deseja impor. A especificidade das habilidades basta como premissa para a intermediação. Dispensamos uma teoria da firma, custo fixo de contratação, margem protegida e salto exógeno. A convexidade permite ganhos marginais crescentes com valor contínuo.

**Próximos passos, em ordem.**

1. Isolar a competição em preços. Usar $h=v(q_L)-v(P_j)$ e $l=[v(q_S)-v(P_j)]_+$ para líder e seguidora. Distinguir $h-l$ da distância técnica $d=q_L-q_S$. Comparar fechamento e publicação por cada posição, incluindo cópia que empata com a seguidora e paridade. Separar vantagem comercial, receitas e perdas absolutas e proporcionais. Explicitar se $P$ está fixo ou acompanha as firmas.
2. Depois, estudar o efeito das receitas sobre o financiamento do treino e a ultrapassagem.
3. Só então voltar à abertura bilateral com renda nacional como objetivo para ambos os governos. A conjectura de abrir atrás e fechar à frente continua em teste. A antecipação de escolhas futuras e a integração com M3–M5 ficam para discussão posterior.

### Referências para as etapas seguintes e resultados com demanda linear

- **Decisão do autor em 15/12/2026.** Usar persistência informacional integral na base e deixar $\chi$ parcial como parâmetro opcional. Adiar vigilância e punição de quem fiscaliza, que acrescentariam um mecanismo distinto. O autor aprovou isolar a competição por tarefas com cópias antigas e depois incorporar o financiamento estatal para estudar a ultrapassagem. Não introduzir fricção de cópia para sustentar a liderança. A hipótese de que a China líder fecharia para capturar rendas é uma conjectura a testar.
- **Decisão do autor sobre renda em 15/12/2026.** Capturar renda é um objetivo em si. Todos os governos valorizam a riqueza de sua sociedade, inclusive EUA e China. Considerar a complementaridade das tarefas do O-Ring. O peso relativo da renda, a contabilidade, a mesma base para treino e as regras contratuais bilaterais são propostas de trabalho.
- **Retomada da etapa bilateral.** Consultar a [nota sobre renda e liderança](../../model/ia_china_rendas.md), o [PDF](../../output/pdf/ia_china_rendas.pdf) e a [auditoria](../2026-12-15_auditoria-china-rendas.md). Só compradores externos, propriedade nacional. Renda incremental igual a receita de exportação mais retorno líquido do treino. O subsídio é transferência interna e há um custo fiscal adicional. Usar o peso zero apenas como comparação. Os dois produtores podem abrir ou financiar uma geração fechada. O contrato garante adesão para cada ação da rival, com pagamento ótimo também fora do caminho. Não descartar a publicação redundante sem checar o efeito sobre a compensação rival.
- **Resultado bilateral.** A líder fecha contra cada ação se a redução do avanço rival não supera a vantagem cedida mais a perda de renda ponderada e o custo interno líquido. No ramo ativo, cada ganho de abrir cai estritamente com o peso comum da renda. O maior dos cortes garante fechamento contra as duas ações. No exemplo encadeado do item 6, a China abre atrás, ultrapassa e fecha na janela seguinte com os mesmos parâmetros nacionais. Cada governo olha apenas uma janela. Não se resolveu a antecipação da próxima escolha. Os casos da seção 6 isolam o papel da renda do custo de compensar a firma.
- **Reprodução bilateral.** Na raiz, `Rscript --vanilla model/verificar_china_rendas.R` e `sh model/compilar_china_rendas.sh`. [Script](../../model/verificar_china_rendas.R), [revisão de R](../2026-12-15_china-rendas-revisao-r.md) e [tabelas](../2026-12-15_china-rendas-resultados.md). Duas execuções finais coincidiram por SHA-256 e as seis páginas passaram pela conferência visual. Sem calibração ou prova em Lean.
- **Referência de competição anterior.** A [nota](../../model/ia_china_tarefas.md) e o [PDF](../../output/pdf/ia_china_tarefas.pdf) resolvem uma janela de treino. As seções 1–3 resolvem a competição em preços e as seções 4–7 o financiamento. A nova demanda substitui a perda fixa de licença e a alternativa externa binária somente nesta peça. Não somar as duas receitas. A solução anterior de M1–M5 abaixo é a referência para integração, não uma continuação já compatível com os novos preços.
- **Hipóteses da nota linear de uma janela.** Tarefas aninhadas, preço uniforme pelo conjunto, tipos uniformes e cópia pública como opção gratuita. A cópia iguala imediatamente a capacidade de uso. Nesta janela supusemos também que ela fornece a mesma base para o próximo treino, com intercepto igual ao nível acessível mais progresso comum. A receita da firma afeta investimento e adesão. O governo de M2 só valoriza posição relativa líquida do custo fiscal. Não há utilidade direta pela renda de monopólio. A liderança após o treino é medida antes de uma nova publicação.
- **Conclusão condicional.** Abertura ótima se a redução do avanço americano supera a vantagem cedida por cópia e o custo chinês líquido. Se a China começa atrás e os treinos melhoram ambos os níveis, ultrapassa sob o contrato escolhido quando $HN_j>A_j\exp((U-C)/\beta)$. A cópia antiga pode baratear a adesão o suficiente para gerar renovação sem início mesmo sem M4. Há exemplo de abertura inicial e ultrapassagem. A liderança não garante fechamento para todo custo fiscal. Os exemplos são estados comparados e não uma trajetória de equilíbrio.
- **Verificação e reprodução.** Na raiz, executar `Rscript --vanilla model/verificar_china_tarefas.R` e `sh model/compilar_china_tarefas.sh`. [Script](../../model/verificar_china_tarefas.R), [revisão prévia](../2026-12-15_china-tarefas-revisao-r.md), [resultados](../2026-12-15_china-tarefas-resultados.md) e [auditoria](../2026-12-15_auditoria-china-tarefas.md). Duas execuções do script final geraram o mesmo SHA-256 da tabela. Conferidos 108 subjogos em grade, 11 cenários e as cinco páginas renderizadas. Exercício sintético, sem estimação empírica ou Lean.

- **Decisões do autor.** Trabalhar separadamente a mobilidade e a abertura. A preferência relativa de uma mesma elite deve ser comparada na margem, tudo o mais constante. Na frente chinesa, estudar a corrida tecnológica e a coerção sobre terceiros. Financiar a abertura pode ser necessário. O governo pode condicionar a transferência à publicação, sem segunda oferta após recusa. Continua livre para financiar um programa fechado desde o início. A empresa importadora compra a licença e suporta uma fração $\alpha$ do custo diplomático. O governo decide depois se cede. A extensão com comprador unitário serve de comparação. A produção de capacidade segue a decisão logarítmica acima.
- **Versão vigente.** As notas da tabela até M5 são as fontes atuais. Para M1–M4, [script](../../model/verificar_china_m1_m4_boxcox.R), [revisão em R](../2026-12-15_revisao-r-m4-informacao.md), [resultados](../2026-12-15_china-m1-m4-resultados.md), [auditoria M1–M3](../2026-12-15_auditoria-china-log-m1-m4.md) e [auditoria do M4 atual](../2026-12-15_auditoria-m4-informacao.md). Exemplos sintéticos. Não houve calibração, estimação empírica ou prova em Lean.
- **M1 e M2.** Com a log, o ganho tecnológico da abertura depende das quedas proporcionais de investimento. A produtividade relativa $H$ altera paridade e distância, mas cancela na vantagem de abrir, mesmo após otimização nas hipóteses atuais. Não transportar o limiar linear de 1,2. Com $\beta=1$ e os parâmetros ilustrativos, os subsídios ótimos F/O são 0,527693 e 3. Em M2, a abertura reduz a distância, mas seu ganho líquido é −0,404329. O objetivo valoriza posição relativa mesmo sem cruzar a fronteira.
- **M3.** O preço desconta apenas a fração do custo político que a compradora suporta. Na log com os valores do exemplo, elevar $\alpha$ aumenta a vantagem de publicar. O sinal na referência linear era o oposto. Com $\alpha=1/4$, o ganho externo líquido de abrir é 0,058964. Não impor esse valor como benefício fixo ao mudar a tecnologia ou a incidência.
- **Decisão do autor sobre M4 em 15/12/2026.** O mecanismo é o controle da informação. Abuso de poder abrange o uso da posição pública para agir fora da norma em benefício próprio. O valor de ocupar o cargo inclui poder abusar e evitar ser vítima do sucessor. Com responsabilização plenamente eficaz para todos, ambos os motivos desaparecem. Isso vale no exercício que exclui outros prêmios do cargo. A alternância por eleição é uma regra distinta da capacidade de impedir o abuso.
- **Tradução proposta.** $\eta$ é a probabilidade de uma tentativa gerar informação pública verificável. $\sigma$ é a chance de impedir ou reverter o abuso dado que a informação circulou. A vantagem de ocupar o cargo é $(R+S)(1-\eta\sigma)$. Na decisão de abertura com titular fixo, só entra $R$, o ganho que o titular arrisca perder. Com benefício internacional dado, mais informação doméstica não causa reabertura por dissuasão. A comparação entre aceitar eleições e impedi-las é separada, mantendo fixas a chance eleitoral, a política tecnológica e a eficácia do controle.
- **Alternativa descartada.** A [fiscalização de subordinados](../../model/arquivo_m4_local/model/ia_china_m4_controle.md) permitia que o centro ganhasse com a disciplina alheia, mas deixava de fora o interesse do próprio governante em poder abusar. Seu [script](../../model/arquivo_m4_local/model/verificar_china_m1_m4_boxcox.R) e [tabelas](../../model/arquivo_m4_local/quality_reports/2026-12-15_china-m1-m4-resultados.md) foram preservados com os hashes anteriores. Os intervalos de fechamento daquela versão foram aposentados.
- **Referências preservadas.** [M1–M2 linear](../../model/linear_2026-12-15/ia_china_m1_m2_financiamento.md), [M3 linear](../../model/linear_2026-12-15/ia_china_m3_coercao.md) e [M4 linear](../../model/linear_2026-12-15/ia_china_m4_controle.md) correspondem aos hashes das auditorias [M1–M2](../2026-12-14_auditoria-china-m1-m2.md), [M3](../2026-12-15_auditoria-china-m3.md) e [M4](../2026-12-15_auditoria-china-m4.md). A [primeira nota de renovação](../../model/ia_abertura_china.md) e a [auditoria respectiva](../2026-12-14_auditoria-abertura.md) tomaram o benefício externo como dado. A persistência de uma abertura herdada requer perda política residual. Reexaminar ao integrar o jogo.
- **Passagem a M5 em 15/12/2026.** O autor aceitou manter provisoriamente as duas simplificações de M4. O titular continua no poder ao escolher a política tecnológica e a reação à informação é resumida por $\sigma$. Os demais detalhes de M5 são propostas. Há uma firma por geração, divulgação apenas da versão corrente e nenhuma possibilidade de retirar cópias antigas. A aptidão comercial depende da distância à qualidade americana. O controle social pode persistir após a obsolescência comercial. A identificação da vida comercial com a vida política foi evitada porque eliminaria, por construção, o efeito da informação herdada no caso curto.
- **M5.** Retornos internacionais vêm dos preços, concessões e investimentos de M1–M3. O governo escolhe subsídios considerando a continuação. Uma geração fechada pode receber apoio extra para viabilizar a abertura seguinte. Com hardware relativo igual a 1 e demanda exigente, há renovação contínua com distância 2,387. Pode haver renovação sem iniciação quando $(1-\chi)c<G\le c$, onde $\chi$ é a fração da perda informacional que uma cópia antiga ainda impõe e $c=0{,}3\sigma$ no exemplo. Com maior tolerância do comprador, o governo publica a cada duas rodadas e a distância pública alterna entre 2,035 e 3,635. Nenhum desses números é parâmetro de atraso. A chegada do hardware continua exógena. A dinâmica foi resolvida em dois casos logarítmicos, sem generalização para todos os valores da Box–Cox.
- **Verificação de M5.** [Script](../../model/verificar_china_m5.R), [resultados](../2026-12-15_china-m5-resultados.md), [registro das interfaces e revisão de código](../2026-12-15_china-m5-verificacao.md) e [auditoria analítica](../2026-12-15_auditoria-m5.md). A transição na data $T$ e a persistência parcial são analíticas. A verificação em R usa casos estacionários e persistência integral.
- **Leituras seguintes.** Após a nova nota e sua auditoria, ler a nota de M5 e o contrato, depois as notas M1–M4 e as auditorias indicadas. Para a outra frente, ler o [modelo de mobilidade](../../model/ia_mobilidade_preferencias.md), a [extensão contínua](../../model/ia_mobilidade_margem_continua.md) e a [auditoria](../2026-12-14_auditoria-mobilidade.md). Para o contexto, ver o [esboço inicial](2026-12-14_mobilidade-e-pesos-abertos.md) e o [programa de interesses materiais](2026-12-12_programa-interesses-materiais.md).
