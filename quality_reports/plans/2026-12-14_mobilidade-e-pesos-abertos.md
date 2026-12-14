# Mobilidade da renda da IA, acesso e preferências de regime

14/12/2026. Nota de discussão. A proposta do autor é estudar separadamente a mobilidade assimétrica da IA e a escolha chinesa de abrir pesos, depois juntá-las com uma defasagem tecnológica aproximadamente fixa. Os jogos, valores e hipóteses abaixo são propostas dos agentes. Nenhuma mudança decidida na sequência do paper.

## Exemplo hipotético à mão

Um modelo aberto melhor pode levar a elite de um país importador a restringir as eleições mesmo que a empresa local continue usando o modelo fechado. Uma segunda melhora pode restaurar o apoio da elite à democracia. Cada linha compara uma economia em equilíbrio, sem custos herdados de mudança de regime.

Há 40 de renda tradicional e mais 60 para as firmas locais com o serviço fechado. O fornecedor estrangeiro recebe 20 e gasta 14, que economiza se sair. Aceita pagar até 30% sobre sua receita. Os contratos e as rendas antes de impostos estão dados. Se ele sair, a alternativa aberta rende B no lugar dos 60, já descontados os custos locais. A maioria escolhe uma alíquota comum de até 60% sobre as três rendas e recebe a arrecadação. Com o fechado, arrecada no máximo 36, ou 30% de 120. Sem ele, arrecada 60% de 40 + B. Restringir eleições custa 68 à elite e zera os impostos, deixando 32 líquidos.

| B | Receita da maioria com aberto | Sua escolha sob democracia | Renda da elite sob democracia | Regime e tecnologia no importador | Lucro do fornecedor após imposto na fonte | Regime nos EUA no exemplo abaixo |
|---|---|---|---|---|---|---|
| 10 | 30 | Fechado | 70 | Democracia, fechado | 0 | Democracia |
| 30 | 42 | Aberto | 28 | Autocracia, fechado | 6 | Autocracia |
| 50 | 54 | Aberto | 36 | Democracia, aberto | 0 | Democracia |

Na linha do meio o governo eleito aceitaria perder o serviço para arrecadar mais. A elite impede essa política ao custo de 68. Na última linha, a opção aberta preserva renda suficiente para a elite aceitar a alíquota de 60%. A escolha da tecnologia sob democracia é contrafactual na linha do meio.

Nos EUA, suponha uma base doméstica de 50 mais o lucro líquido externo do fornecedor, toda da elite, tributável a 40% sob democracia. Restringir eleições custa 21 e elimina esse imposto. A conta da elite americana é 20, 22,4 e 20 sob democracia, respectivamente. A mudança de regime nos EUA depende da exposição fiscal das rendas externas e de a elite estar perto da indiferença.

## Jogo do país importador

Informação completa. A elite escolhe manter as eleições ou restringi-las ao custo c. A restrição impõe imposto zero. Com eleições a maioria maximiza receita. O fornecedor decide se continua atendendo e, na saída, as firmas usam a alternativa aberta. Em empate o fornecedor serve, a maioria preserva o fechado e a elite aceita eleições. O custo c resume a resistência política. A escolha da elite determina o regime por hipótese.

Defina K e U como as rendas tradicionais e adicionais locais com o fechado, F como a receita externa bruta e f como o custo evitável. A alíquota máxima é h. Suponha $0<m=1-f/F<h<1$ e $0\le B<U$. O imposto sobre F incide na fonte antes da dedução de f. Um imposto proporcional sobre o lucro econômico líquido do fornecedor, sozinho, não gera esse limiar interior.

Por indução retroativa, o fornecedor permanece se $(1-t)F\ge f$. A maioria compara $m(K+U+F)$ a $h(K+B)$. Logo, preserva o fechado quando $B\le B^*=m(K+U+F)/h-K$. A restrição dá $K+U-c$ à elite. Democracia é escolhida se $c\ge c^*(B)$, com

$$
c^*(B)=
\begin{cases}
m(K+U),& B\le B^*,\\
K+U-(1-h)(K+B),&B>B^*.
\end{cases}
$$

Se $0<B^*<U$, existe uma faixa de custos com democracia, restrição e novamente democracia à medida que B aumenta. Basta $h(K+U)<c<K+U-(1-h)(K+B^*)$. No exemplo, a maioria muda de política acima de 20 e a elite volta a aceitar eleições a partir de 40.

**Teste decisivo.** Com alíquotas separadas, a maioria escolhe h sobre a renda doméstica e m sobre F. Isso rende $h(K+U)+mF>h(K+B)$. A alternativa aberta perde efeito sobre o regime. O próximo exercício deve derivar a ligação entre as duas bases, por exemplo de dificuldades de observar onde o lucro foi gerado e da capacidade de renegociar o contrato. É preciso testar também se o fornecedor aceitaria um contrato que lhe deixa renda zero, se o preço pode mudar e se a maioria valoriza diretamente a produção.

**Canal americano.** Depois da decisão no importador, a elite nos EUA escolhe entre tributação s sobre a base imóvel $H+\Pi$ e restrição ao custo $c_{US}$. O lucro externo $\Pi$ é líquido do custo e do tributo na fonte. O imposto americano sobre lucro líquido preserva a condição de atendimento. A mudança da primeira para a segunda linha induz restrição também nos EUA se $sH<c_{US}<s(H+F-f)$. Essa hipótese de incidência exige justificativa própria. Manter pesos privados não implica operar apenas nos EUA.

## Jogo separado de abertura na China

Para cada geração, uma firma precisa de um subsídio mínimo $r(d)$ igual à perda líquida de exclusividade, já deduzido o ganho com serviços complementares. Aceita em empate. O governo paga esse valor se decidir induzir a publicação e incorre em custo político $p(d)$ por perder controle sobre os usos domésticos. Escreva $C(d)=r(d)+p(d)$, com custos não negativos. A justificativa de p em termos da sobrevivência do governante é uma questão aberta.

A fronteira avança uma geração por período. A idade d é a distância até essa fronteira. O importador usa a cópia enquanto $d\le D$, por exemplo se o ganho líquido de autonomia a cobre a perda de desempenho $\Delta d$, com $D=\lfloor a/\Delta\rfloor$. Suponha disponíveis as idades de 0 a D, nenhuma cópia útil de início, custos estacionários, desconto $0<\delta<1$ e ganho G por período de uso externo. Uma cópia já publicada continua disponível.

Publicar em todo período a geração de idade D é ótimo, possivelmente com empates, quando

$$
G\ge C(D),\qquad
C(d)\ge C(D)\sum_{j=0}^{D-d}\delta^j\quad\text{para todo }d<D.
$$

A primeira comparação é com a ausência de novas publicações. A segunda compara uma versão mais recente que dura vários períodos ao custo descontado de renovar uma versão antiga a cada período. Publicar antes de a cópia expirar pode ser adiado sem perda de cobertura. Com custos altos para todas as idades, fechar as próximas gerações é ótimo se $C(d)\ge G\sum_{j=0}^{D-d}\delta^j$ para toda idade elegível. Se apenas o custo das recentes cai, pode haver intervalos entre publicações.

## Como ligar as peças

O jogo chinês entrega a idade da melhor cópia disponível. O jogo doméstico a traduz em renda líquida B, que varia com a capacidade local de computação. Ele devolve a adoção efetiva e o lucro externo americano. O limiar de adoção D do jogo chinês isolado deve então ser substituído pela escolha de equilíbrio. A segunda linha da tabela não gera benefício chinês por adoção. Se o único importador estiver nesse caso e só a adoção gerar retorno, a China não pagaria um custo positivo apenas para produzir esse resultado em um período. Uma mesma publicação pode ser adotada em outros países ou em períodos futuros. Examinar primeiro dois importadores com custos locais distintos e uma publicação comum.

## Fontes consultadas em 14/12/2026

- [Boix, Democracy and Redistribution, capítulo de evidência empírica](https://www.cambridge.org/core/books/abs/democracy-and-redistribution/empirical-evidence/2A5A9F1E417E7701B9FF93F9A81958F5). A mobilidade dos ativos de seus proprietários pode reduzir a ameaça redistributiva. O jogo acima é construção própria.
- [OpenAI, processamento na Europa](https://openai.com/index/introducing-data-residency-in-europe/), [gpt-oss](https://help.openai.com/en/articles/11870455-openai-open-weight-models-gpt-oss) e [DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1). Distinguir país, localização da inferência e capacidade de operar uma cópia independente. A defasagem fixa é hipótese.

## Estado

- **Situação.** Exploração em paralelo dos dois mecanismos e conferência analítica por terceiro agente. Exemplo sintético à mão, sem scripts, sem calibração e sem solução conjunta dinâmica. Nenhuma alegação de novidade verificada.
- **Decisões.** O autor propôs a decomposição. As especificações são provisórias. Evitou-se identificar localização dos servidores com tributabilidade por serem condições distintas. O caso de impostos separados foi mantido como teste por eliminar o mecanismo.
- **Próximos passos sugeridos.** Primeiro derivar a incidência fiscal conjunta e permitir renegociação. Em paralelo, fundamentar o custo de controle político e a decisão da firma chinesa. Depois ligar os jogos com dois importadores, verificando se a adoção financia a abertura. Conferir a literatura antes de escolher a contribuição.
- **Retomada.** Ler esta nota, o [programa de interesses materiais](2026-12-12_programa-interesses-materiais.md) e a [conjectura da indispensabilidade](2026-12-12_dois-periodos-indispensabilidade.md). O novo exercício investiga a primeira transformação descrita pelo autor e conversa com a divisão da elite no passo 3.
