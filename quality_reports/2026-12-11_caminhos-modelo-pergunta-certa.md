# Caminhos para o modelo: qual pergunta o paper responde

**Data**: 2026-12-11
**Status**: linha decidida pelo autor em 11/12/2026 (ver "Decisão" logo abaixo); exemplo do caminho 1 concluído em 12/12/2026 (ver "Estado"); aberta a decisão sobre como seguir depois do exemplo, além das decisões 2 e 3 da seção 4
**Origem**: pedido do autor em 11/12/2026: "Todos os caminhos do modelo ou dão respostas óbvias, que não requerem modelos, ou são muito mecânicos e faltam microfundação e trade-offs."
**Relação com a decisão 3.3 do plano de portfólio** (linha de novembro com $b_S < b_A$): a recomendação abaixo mantém o jogo político e o bloco de mudança estrutural do esboço de novembro e transforma $b_S < b_A$ de hipótese em resultado.

**Alcance do que está aqui.** Os mecanismos são esboços do agente, feitos no papel, sem derivação completa e sem verificação independente. Nenhum código foi rodado para as seções 1 a 3; só o exemplo do caminho 1, feito depois, tem script e verificação (seção "Estado"). A busca de literatura foi exploratória (cerca de doze consultas), e dois textos próximos não foram lidos por inteiro (Carvalho 2025, bloqueado; Boix et al. 2026, só o resumo). Antes de comprometer a linha escolhida, rodar o `literature-gap`.

---

## Decisão

Resposta do autor em 11/12/2026, à pergunta "Qual linha o modelo do IA-dem deve seguir?": "Caminhos 1 e 2".

### Decisão: linha do modelo
- **Escolha**: caminho 1 (capacidade disruptiva derivada da produção) como base e caminho 2 (adotar e compensar é equilíbrio político?) como pergunta do paper, em sequência. Primeiro passo: exemplo numérico do caminho 1, com os três critérios de abandono da seção 3.
- **Alternativas descartadas**:
  - Caminho 0 (esboço de novembro com $b_S < b_A$ como hipótese): descartado porque o resultado repete a hipótese sobre o parâmetro. Revê a decisão 3.3 do plano de portfólio nesse ponto; o jogo político de novembro fica.
  - Só o caminho 1, com alvo em ciência política: não escolhido.
  - Caminho 3 (demanda e economia de serviçais) como linha principal: descartado porque, com duas classes e sem fricções, os trabalhadores como classe ganham com a redistribuição, e Saint-Paul (2025) ocupa a vizinhança. Fica como módulo.
  - Caminho 4 (direção da tecnologia): descartado por ser o programa de Acemoglu, com modelo dinâmico pesado.
- As razões de descarte são as do memorando, escritas pelo agente; o autor escolheu a linha sem comentá-las.

---

## Estado (12/12/2026)

### Situação atual

**Atualização de 12/12/2026, depois do exemplo.** O autor escolheu a opção A (exemplo de dois períodos) e trouxe uma conjectura: a democracia de massas depende da distribuição da indispensabilidade econômica entre os cidadãos, mesmo condicionalmente à distribuição da riqueza. O estado corrente, a primeira passagem dos dois períodos e a nova decisão aberta estão em `quality_reports/plans/2026-12-12_dois-periodos-indispensabilidade.md`. O que segue nesta seção descreve a situação anterior a essa escolha.

O exemplo numérico do caminho 1 está feito e conferido. Modelo e leitura em `model/exemplo_capacidade_disruptiva.md`; tabelas em `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-resultados.md`.

- **Conferência.** Uma derivação independente, feita a partir das primitivas por outro agente, chegou às mesmas fórmulas. O script resolve a economia e o jogo por métodos numéricos e compara com as fórmulas: 840 comparações, nenhuma fora da tolerância. A revisão do script deu 97/100 na segunda rodada.
- **Pendência.** O autor pediu a derivação no Codex com `gpt-6.3-astra` em esforço xhigh. O Codex recusou o modelo nesta conta. Essa conferência não foi feita.
- **Resultado frente aos três critérios de abandono da seção 3.**
  - (i) Pela metade. A capacidade disruptiva por trabalhador das tarefas restantes sai igual ao prêmio salarial, sem ser imposta. A subida seguida de queda da capacidade agregada não ocorre: com tarefas complementares, a capacidade cresce com a automação e se concentra num grupo cada vez menor e mais bem pago. Além disso, a capacidade não participa da estática comparativa: o esforço que dissuade o proprietário é o mesmo para todo grau de automação. A capacidade nula dos serviços vale só para a perda direta de produção.
  - (ii) Passa sem pagamentos laterais: o ponto em que o grupo deixa de defender a redistribuição é interior. Falha quando o proprietário pode pagar ao grupo: ele sempre compra.
  - (iii) Passa: o emprego é constante, e a previsão difere da do eleitor mediano e da de uma federação única.
- **Leitura do agente.** O exemplo estático entrega um resultado de aristocracia operária: o grupo que consegue vetar a restrição das eleições deixa de querer redistribuição quando o salário dele alcança a renda média. O sinal vem da hipótese de parcela constante no excedente. Sozinho, o exemplo não passa no critério do autor de 11/12/2026. O que ele acrescenta é a separação entre quem detém a capacidade e quem tem interesse na redistribuição.

### Decisão tomada em 12/12/2026: como seguir depois do exemplo

O autor escolheu A. B não foi escolhida e volta como opção 2 do plano de 12/12; C não foi escolhida. As três opções ficam abaixo como registro.

**A. Seguir para o caminho 2 sobre esta economia, com um exemplo de dois períodos.**

- O que é: o grupo das tarefas restantes sabe que parte dele será automatizada no período seguinte. A pergunta é se as eleições sustentam "adotar e compensar" ou se o proprietário compra o grupo com um acordo privado (salário, indenização) e os já deslocados ficam sem quem defenda a transferência.
- Exemplo: com 70% das tarefas automatizadas hoje e 90% amanhã, cerca de metade dos trabalhadores que hoje estão nas tarefas restantes vai para os serviços. No painel de complementaridade estrita, hoje eles perdem com o imposto, porque o salário deles está acima da renda média; amanhã, nos serviços, ganhariam com a transferência, se alguém ainda a defender.
- Ganha: traz o trade-off que falta (o grupo paga hoje por um seguro para amanhã; o proprietário escolhe entre comprar o grupo e enfrentar eleições defendidas). Usa tudo o que já está conferido. É a pergunta que o autor escolheu em 11/12.
- Perde: a lógica de compromisso é a de Acemoglu e Robinson (2000, 2001), e o resultado pode sair como aplicação dela à IA. As fragilidades do bloco estático continuam (parcela constante no excedente; capacidade nula dos serviços só pelo canal direto).
- Encarece depois: se o critério (i) for exigido por inteiro mais adiante, o bloco de produção terá de ser refeito por baixo do exemplo dinâmico.
- Critério de abandono proposto pelo agente: o exemplo precisa prever algo que o modelo de Acemoglu e Robinson não prevê, por exemplo quem recebe a compensação (quem ainda detém tarefas, por acordo privado, e não os já deslocados).

**B. Refazer primeiro a tecnologia, para que a capacidade varie por razão derivada.**

- O que é: derivar do grau de substituição entre tarefas a fração do excedente que o proprietário preserva numa paralisação. Com tarefas complementares a capacidade se concentra (resultado de hoje). Com tarefas substituíveis a paralisação custa cada vez menos ao proprietário, e a capacidade pode subir e depois cair. Isso é conjectura do agente, sem conta feita.
- Exemplo: duas economias com a mesma fração automatizada; numa a IA não cobre nenhuma tarefa dos grevistas, na outra cobre uma parte que cresce com a automação.
- Ganha: atende o critério (i) por inteiro e religa o modelo à pergunta original do projeto, sobre duas trajetórias de automação.
- Perde: o sinal do resultado pode virar o sinal do parâmetro de substituição, que é o defeito apontado pelo autor. Nenhum agente enfrenta trade-off nessa etapa. IA sem custo marginal com tarefas substituíveis exige uma restrição de capacidade que o exemplo não tem.
- Encarece depois: adia o caminho 2 em uma rodada.

**C. Aplicar o critério de abandono pela letra e trocar de linha.**

- O que é: tratar a falha de metade do critério (i) como motivo para abandonar o caminho 1.
- Exemplo: partir para o exemplo de duas coortes do caminho 5 (eleitores informados).
- Ganha: nenhum investimento a mais numa linha cujo primeiro teste falhou pela metade.
- Perde: a separação entre quem detém a capacidade e quem tem interesse, único resultado que passou nas três checagens. Na avaliação do agente, o caminho 5 na forma básica também não passa no critério do autor.

**Recomendação do agente**: A, com o critério de abandono proposto. B se o autor quiser o critério (i) por inteiro antes de qualquer passo dinâmico.

### Decisões registradas

- Linha do modelo: "Caminhos 1 e 2" (autor, 11/12/2026), acima.
- Como seguir depois do exemplo estático: dois períodos, considerando as três transformações da industrialização e a conjectura da indispensabilidade (autor, 12/12/2026). Texto literal do autor no plano de 12/12.
- Decisões de desenho do exemplo (fonte da capacidade, demanda, origem da renda, governante, quem defende as eleições, limite do esforço): provisórias do agente, com alternativas descartadas, na seção 10 da nota do exemplo. O autor não as confirmou.

### Próximos passos

1. Autor decide de onde vem o trade-off no exemplo de dois períodos (três opções na seção 4 do plano de 12/12) e confirma a leitura da transformação 1.
2. Se o acesso ao `gpt-6.3-astra` no Codex for liberado, rodar a derivação lá com o enunciado em `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-prompt-derivacao.md` e comparar.
3. Decisões 2 e 3 da seção 4 (entrega de 31/03/2027; componente empírico) seguem abertas.
4. Antes de comprometer a linha, rodar o `literature-gap`.

### Arquivos a ler na retomada

- `quality_reports/plans/2026-12-12_dois-periodos-indispensabilidade.md` (estado corrente; ler primeiro).
- Este memorando.
- `model/exemplo_capacidade_disruptiva.md` (modelo, leitura dos critérios, objeções da derivação independente, limites).
- `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-resultados.md` (tabelas).
- `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-verificacao-analitica.md` (derivação independente, com a lista de hipóteses que sustentam os resultados).
- `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-revisao-python.md` (duas rodadas de revisão do script).
- `model/mudanca_estrutural_ia_democracia.tex`, seção 2 (jogo político de novembro).

Exemplo numérico e resultados: `model/exemplo_capacidade_disruptiva.md`.

---

## 1. Diagnóstico

Em todas as versões do modelo, o poder político entra como parâmetro: $C_A$ e $\sigma$ no modelo de jogos globais, o tamanho do selectorate na versão 2, $b_S$ e $b_A$ no esboço de novembro. O resultado então repete a hipótese feita sobre o parâmetro. No esboço de novembro isso está à vista na equação central,

$$M_N - M_H = (s_N - s_H)\,(b_S - b_A),$$

cujo sinal é o sinal de $b_S - b_A$. Com $b_S > b_A$ os serviços fortalecem a defesa das eleições; com $b_S < b_A$ enfraquecem, e a conclusão fica próxima de Iversen e Wren (1998).

Falta também um agente que, para ganhar uma coisa, tenha de abrir mão de outra. O governante e a federação seguem regras de limiar. Um resultado que exige modelo aparece quando a mesma mudança puxa a decisão de alguém em duas direções e o equilíbrio decide qual vence.

A saída comum aos caminhos 1 e 2 abaixo: derivar o poder político dos trabalhadores do lugar que ocupam na produção. A literatura chama isso de capacidade disruptiva (Usmani 2018, *AJS*) ou poder estrutural (Wright 2000, *AJS*; Silver 2003): o quanto para quando o trabalhador para. Mitchell (2011, *Carbon Democracy*) defende que mineiros, ferroviários e portuários conquistaram a democracia de massas porque podiam interromper o fluxo de carvão. No esboço de novembro, esse é o parâmetro $d_j$ ("quanto a ação coordenada pesa no cálculo do governo"), hoje livre.

---

## 2. Os caminhos

### Caminho 0. Seguir com o esboço de novembro com $b_S < b_A$

- **Pergunta**: a renda gerada pela IA, ao ir para serviços menos organizados, enfraquece a defesa das eleições?
- **Ganha**: barato; semanas de trabalho; cumpre a entrega de 31/03/2027 sem risco.
- **Perde**: o resultado é a hipótese. Nota para periódico de área.
- **Custo posterior**: qualquer tentativa de subir de patamar exige refazer o bloco de produção, que é o que os caminhos 1 e 2 fazem.

### Caminho 1. Pleno emprego salva a democracia?

- **Pergunta**: se os deslocados pela IA encontrarem emprego em serviços (o cenário de Imas), a democracia se sustenta?
- **Mecanismo**: a capacidade de um grupo de dissuadir o governante é o produto que para quando o grupo para. Com tarefas complementares (O-Ring, Gans e Goldfarb 2026), a automação parcial aumenta o valor das tarefas humanas que restam. Quem fica nelas ganha capacidade disruptiva por pessoa e salário. Quem vai para serviços produz de forma separável: ao parar, interrompe só o próprio produto. Quando a última tarefa é automatizada, a capacidade do setor cai a zero.
- **Resultados esperados** (conjecturas):
  1. $b_S < b_A$ deixa de ser hipótese e passa a decorrer da tecnologia.
  2. A capacidade disruptiva agregada sobe com a automação parcial e despenca na automação completa. O sinal de $\rho$ no esboço de novembro depende do tipo de automação: negativo sob complementaridade, positivo quando a IA substitui o grevista. A tipologia de maio (substituição ou O-Ring) volta com microfundação.
  3. A capacidade se concentra num grupo pequeno e bem pago, que sob democracia é contribuinte líquido. O grupo que tem a capacidade perde o interesse na redistribuição; a maioria que tem o interesse fica sem a capacidade. A democracia pode cair com pleno emprego e antes de o trabalho se tornar dispensável.
- **Trade-offs dos agentes**: o grupo das tarefas restantes escolhe entre um acordo em separado com o governante (renda líquida maior hoje) e a defesa das eleições (seguro contra ser o próximo automatizado). O governante escolhe entre conceder a todos, comprar os poucos ou automatizar a última tarefa. A maioria escolhe quanto tributar o grupo de que depende para ser defendida.
- **Exemplo**: operadores de guindaste portuário são poucos, muito bem pagos e capazes de parar o comércio exterior de um país. Em 1920, uma greve geral derrotou o golpe de Kapp na Alemanha.
- **O que reaproveita**: o jogo político do esboço de novembro (seção 2), o bloco de demanda não homotética (para onde vão os deslocados), as notas sobre trabalho relacional (por que o serviço tem capacidade disruptiva baixa).
- **Ganha**: resultado não monotônico, derivado; contradiz a leitura de que emprego preservado basta.
- **Perde**: exige bloco de produção por tarefas e três grupos no lugar da federação unitária. A literatura de dualização em economia política comparada (Rueda 2005; Emmenegger et al. 2012) descreve verbalmente a divisão entre protegidos e desprotegidos; a novidade tem de vir da não monotonicidade e do desfecho de regime.
- **Vizinhos encontrados**: Acemoglu e Restrepo (2024, NBER 32536), firmas automatizam primeiro os postos em que o trabalhador recebe renda acima do custo de oportunidade; é o análogo no nível da firma. Não encontrei modelo formal da tese de Mitchell nem da capacidade disruptiva sob IA.

### Caminho 2. Dá para adotar a IA e compensar os perdedores?

- **Pergunta**: a recomendação corrente entre economistas, adotar a IA e redistribuir os ganhos, é um equilíbrio político?
- **Mecanismo**: parte do poder da maioria hoje vem de seu trabalho ser necessário. A adoção retira isso. A promessa de transferências futuras terá de ser cumprida por um governo que já não depende de quem as recebe. Antecipando, a maioria prefere instrumentos que preservam a própria indispensabilidade (exigência de humano na operação, proibição de automação completa), que desperdiçam parte do ganho, a transferências, que são eficientes e revogáveis.
- **Resultados esperados** (conjecturas):
  1. "Adotar e compensar com transferências" não se sustenta quando a adoção reduz a capacidade disruptiva abaixo do limiar de dissuasão.
  2. Regras de humano na operação são escolhidas em equilíbrio como dispositivo de compromisso.
  3. Um terceiro instrumento, a propriedade do capital de IA pelos trabalhadores, pode ser crível onde a transferência falha, se expropriar as cotas dos trabalhadores abalar o direito de propriedade de que a própria elite depende. Esta é a conjectura menos segura.
- **Trade-off dos agentes**: a maioria troca eficiência (ganho de produtividade) por poder futuro. A elite troca parte da renda (cotas, regras) pela adoção.
- **Exemplo**: sindicatos nos EUA patrocinam projetos que proíbem caminhões autônomos sem operador humano; o regulamento europeu de IA exige supervisão humana em sistemas de alto risco (art. 14). Os portuários americanos, em 2024, puseram a proibição de automação no centro da pauta, ao lado do reajuste (de memória, a conferir).
- **Ascendência**: Acemoglu e Robinson (2001, *APSR*, "Inefficient Redistribution"): sem compromisso sobre política futura e com poder crescente no tamanho do grupo, o grupo prefere subsídio ineficiente, que o mantém grande, a transferência eficiente.
- **Ganha**: é a pergunta de maior interesse geral e com implicação normativa (renda básica, regras de humano na operação, propriedade). Contradiz uma posição que economistas de fato sustentam (por exemplo, o tratamento fiscal em Korinek e Lockwood 2026 supõe um Estado capaz de tributar a renda da IA).
- **Perde**: o parecerista dirá "Acemoglu e Robinson (2001) aplicado à IA". A resposta depende de o poder vir da indispensabilidade derivada no caminho 1, da decisão de adoção e do instrumento de propriedade. Sozinho, sem o caminho 1, volta a ser mecânico.
- **Custo posterior**: modelo dinâmico (dois períodos no mínimo); a entrega de 31/03/2027 ficaria restrita à parte estática.

### Caminho 3. Os perdedores vão votar por redistribuir?

- **Pergunta**: numa economia em que o emprego dos trabalhadores vem do consumo de quem é dono da IA, a maioria apoia tributar essa renda?
- **Teste no papel**: com duas classes (donos do capital de IA, que produz bens; trabalhadores, que produzem serviços), preferências não homotéticas comuns, salário flexível e pleno emprego, tributar os donos e transferir aos trabalhadores equivale a uma transferência de dotação numa economia de troca com dois agentes e dois bens. Sob equilíbrio único e estável no sentido walrasiano, quem recebe ganha (resultado clássico do problema da transferência; Samuelson 1952; Bhagwati, Brecher e Hatta 1983, de memória). O salário em unidades de bens cai, e a transferência mais do que compensa. Os trabalhadores como classe apoiam a redistribuição.
- **O que sobra**: perdem os trabalhadores com renda específica de clientes ricos (o chef da nota `model/ia_autoria_e_interesses_comuns.md`, que já registra ganho agregado $T(1-m) > 0$). Vira fragmentação entre trabalhadores, que exige rendas específicas ou fricções para atingir uma maioria.
- **Vizinho encontrado**: Saint-Paul (2025, IZA DP 17682) tem preferências não homotéticas, IA que elimina o trabalho qualificado, oligarcas com poder político e a escolha entre renda básica e bloquear a IA, do ponto de vista dos donos da tecnologia.
- **Veredito**: módulo para o caminho 1 (explica a capacidade baixa e a divisão dos serviços), sem força para ser o paper.

### Caminho 4. Quem escolhe o tipo de IA?

- **Pergunta**: o regime político molda a direção da tecnologia (automatizar ou complementar), e a direção realimenta o regime?
- **Ganha**: pergunta grande; equilíbrios múltiplos.
- **Perde**: é o programa de Acemoglu (aula Nobel na *AER* 2025; Acemoglu, Autor e Johnson 2026, NBER 34854). Modelo dinâmico pesado, risco alto de antecipação.
- **Veredito**: evitar como linha principal. A melhor parte entra no caminho 1 como um resultado: o governante automatiza a última tarefa para escapar da capacidade disruptiva, além do ganho de custo.

### Caminho 5. A IA reduz o número de eleitores informados? (ideia do autor, 11/12/2026)

Nas palavras do autor: "Se IA reduzir o retorno de skilled workers, reduz o retorno a investir em educação, reduz o número de cidadão informados (na clássica divisão de informed e uninformed voters) numa democracia. E aí couple isso com algum modelo padrão sobre efeitos de informed voters e agora com um choque exógeno microfundamentado que reduz o percentual de informed voters."

Avaliação do agente, ainda sem decisão do autor.

- **Na forma básica, cai nos três testes do diagnóstico.** A estática comparativa na parcela de informados já existe: em Baron (1994) e em Grossman e Helpman (1996), quanto mais eleitores desinformados, mais a política pende para quem financia campanhas. O sinal do resultado seria o do modelo padrão, e nenhum agente escolhe entre duas coisas: a educação é decidida pelo salário, e a informação política vem como subproduto.
- **Três elos frágeis.**
  1. A premissa econômica é contestada. Um preprint de 2026 tem modelo de tarefas em que a IA reduz o retorno da escolaridade nas tarefas que ela executa; Hanushek (2026) defende que o valor da educação sobe.
  2. A correlação entre escolaridade e informação política é forte, e a causalidade é disputada (Kam e Palmer 2008; Sondheimer e Green 2010; de memória).
  3. Em Feddersen e Pesendorfer (1996) os desinformados se abstêm e a eleição agrega informação com poucos informados. Nesse tipo de modelo a parcela de informados pode não alterar o resultado.
- **Vizinhos.** Glaeser, Ponzetto e Shleifer (2007): a educação aumenta o benefício da participação cívica e torna a democracia mais estável; é o ancestral direto. Campante e Chor (2012): os escolarizados participam mais da política onde o retorno econômico da qualificação é menor, porque o custo de oportunidade é menor. Bourguignon e Verdier (2000): a elite decide se educa os pobres, pesando o ganho de produtividade contra a perda de poder político (de memória). Não encontrei modelo formal de IA, retorno da educação e eleitores informados.
- **Duas torções que dariam resultado não óbvio.**
  1. *Efeito de período e efeito de coorte com sinais opostos.* Pela lógica de Campante e Chor, quando a IA derruba o retorno da qualificação, as coortes já escolarizadas passam a ter custo de oportunidade menor para a política e participam mais (efeito de período sobre quem já tem o diploma). As coortes que decidem a escolaridade depois do choque investem menos e chegam menos informadas (efeito de coorte). Previsão: pico de participação informada seguido de queda, coorte a coorte.
  2. *Quem paga pelo cidadão informado.* O prêmio salarial financia a informação política como subproduto. Sem o prêmio, a educação cívica passa a depender de decisão política: de um eleitorado cada vez menos informado, ou de uma elite que, em Bourguignon e Verdier, só educa os pobres quando o ganho de produtividade compensa a perda de poder, ganho que a IA elimina. Pode haver dois estados estacionários, um com eleitorado informado que financia educação e outro sem.
- **Ligação com a linha escolhida.** A estrutura é a mesma dos caminhos 1 e 2: uma capacidade política da maioria (a capacidade disruptiva, a informação) é subproduto da demanda pelo trabalho dela, e a IA retira a demanda. Pode entrar como segundo canal no mesmo paper ou como paper irmão.
- **Veredito do agente.** Como linha principal perde para os caminhos 1 e 2: tem ancestral direto, um elo empírico disputado e nenhum trade-off na forma básica. Como segundo canal, vale um exemplo com duas coortes depois de o exemplo do caminho 1 passar.

---

## 3. Recomendação do agente

Caminho 1 como motor e caminho 2 como pergunta do paper, nessa ordem.

1. **Exemplo numérico do motor** (regra do projeto: exemplo antes do modelo geral). Um setor com tarefas complementares, um setor de serviços separável, o jogo político de novembro com $d_j$ derivado e três grupos. Critérios para abandonar: (i) $b_S < b_A$ e a subida seguida de queda não saem sem serem impostos; (ii) o ponto em que o grupo das tarefas restantes aceita o acordo em separado não é interior num conjunto aberto de parâmetros; (iii) a previsão coincide com a de um modelo em que só o emprego importa.
2. **Página da afirmação central e `literature-gap`** (já previstos para 24/12 a 31/01 no plano de portfólio), agora sobre a pergunta do caminho 2.
3. **Camada de dois períodos** (compromisso e instrumentos), depois de o motor passar.

**Sobre a AER.** A revista publica pouca teoria pura de economia política, quase sempre de autores do núcleo da área. Nenhum caminho torna a publicação provável. O que mais aumenta a chance é juntar ao modelo um fato nítido que ele explica e os concorrentes não: sindicatos que pedem proibição de automação em vez de indenização; a difusão de leis de humano na operação. Sem evidência, os destinos realistas para os caminhos 1 e 2 são *APSR*, *AJPS* e *JOP*.

---

## 4. Decisões que cabem ao autor

Em ordem de dependência.

1. **Linha**: (a) caminhos 1 e 2 em sequência, recomendada; (b) só o caminho 1, com alvo em ciência política; (c) caminho 0. A escolha (a) ou (b) revê a decisão 3.3 no ponto em que ela mantinha $b_S < b_A$ como hipótese; o jogo político e o bloco de demanda ficam.
2. **Entrega de 31/03/2027**: com (a), "modelo com proposições verificadas" passa a significar a parte estática (caminho 1); a camada dinâmica fica para depois. Com (c), a entrega original se mantém.
3. **Evidência**: decidir, depois do exemplo numérico, se o paper terá componente empírico.

---

## 5. Literatura consultada nesta sessão

- Saint-Paul (2025), "Artificial Intelligence, the Collapse of Consumer Society, and Oligarchy", IZA DP 17682. Lido: resumo e introdução. <https://docs.iza.org/dp17682.pdf>
- Gans e Goldfarb (2026), "O-Ring Automation", NBER WP 34639. Resumo. <https://ideas.repec.org/p/nbr/nberwo/34639.html>
- Acemoglu e Restrepo (2024), "Automation and Rent Dissipation", NBER WP 32536. Resumo. <https://www.nber.org/papers/w32536>
- Acemoglu e Robinson (2001), "Inefficient Redistribution", *APSR* 95(3). Resumo. <https://econpapers.repec.org/RePEc:cup:apsrev:v:95:y:2001:i:03:p:649-661_00>
- Korinek e Lockwood (2026), "Public Finance in the Age of AI: A Primer", NBER WP 34873. Resumo. <https://www.nber.org/papers/w34873>
- Acemoglu, Autor e Johnson (2026), NBER WP 34854. Só o resultado da busca. <https://www.nber.org/system/files/working_papers/w34854/w34854.pdf>
- Acemoglu (2025), aula Nobel, *AER* 115(6). Só o resultado da busca. <https://shapingwork.mit.edu/wp-content/uploads/2025/06/acemoglu-2025-nobel-lecture-institutions-technology-and-prosperity.pdf>
- Boix, Becher, Gonzalez-Rostani e Stegmueller (2026), "AI's Economy and Its Political and Institutional Consequences", APSA Preprints. Só o resumo; parece empírico. <https://preprints.apsanet.org/engage/apsa/article-details/69f60276d1922e37d504cbb7>
- Carvalho (2025), "The Political-Economic Risks of AI", Oxford DP 1068. Não lido (acesso bloqueado); o resumo indica ensaio. <https://ora.ox.ac.uk/objects/uuid:3e9eaf51-1ce0-42ed-81ce-a44a2a74fcd2>
- Bell e Korinek (2023), "AI's Economic Peril to Democracy". Verbal. <https://www.brookings.edu/articles/ais-economic-peril-to-democracy/>
- Kulveit et al. (2025), "Gradual Disempowerment", arXiv 2501.16946. Verbal. <https://arxiv.org/abs/2501.16946>
- Stiefenhofer (2025), arXiv 2502.07050. Cobb-Douglas sem jogadores estratégicos; poder dos trabalhadores exógeno. <https://arxiv.org/html/2502.07050v1>
- Leis de humano na operação nos EUA (SSRC, 2026). <https://just-tech.ssrc.org/articles/co-opting-or-centering-the-human-worker-in-the-digital-age-an-overview-of-human-in-the-loop-legislation-in-the-united-states/>
- Sindicatos e supervisão humana. <https://nonprofitquarterly.org/unions-lead-the-fight-for-human-oversight-in-ai/>

Para o caminho 5:

- Glaeser, Ponzetto e Shleifer (2007), "Why Does Democracy Need Education?", *Journal of Economic Growth*. Resumo. <https://www.nber.org/papers/w12128>
- Campante e Chor (2012), "Schooling, Political Participation, and the Economy", *REStat*. Resumo. <https://www.hks.harvard.edu/publications/schooling-political-participation-and-economy>
- Preprint de 2026 com modelo de tarefas, educação endógena e IA (desigualdade salarial, sem política). Só o resultado da busca. <https://arxiv.org/abs/2603.05565>
- Hanushek (2026), texto sobre IA e valor da educação. Só o resultado da busca. <https://hanushek.stanford.edu/sites/default/files/Artificial%20Intelligence.09042026.pdf>
- De memória, a conferir: Baron (1994, *APSR*); Grossman e Helpman (1996, *REStud*); Feddersen e Pesendorfer (1996, *AER*); Bourguignon e Verdier (2000, *JDE*); Kam e Palmer (2008); Sondheimer e Green (2010).

Citadas de memória, a conferir: Usmani (2018, *AJS*); Wright (2000, *AJS*); Silver (2003); Mitchell (2011); Iversen e Wren (1998); Rueda (2005); Emmenegger et al. (2012); Samuelson (1952); Bhagwati, Brecher e Hatta (1983).
