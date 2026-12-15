# Quando a líder fecha os pesos?

**Renda nacional, financiamento público e concorrência por tarefas**  
Nota de trabalho de 15 de dezembro de 2026

## 1. Por que proteger uma vantagem?

A China consegue executar dez tarefas e os EUA, nove. Uma cópia gratuita já executa oito. Se a China publicar, ambos passam a executar dez e a receita das duas licenças cai a zero. No exemplo da nota sobre competição por tarefas, a China sacrifica 8 de receita e os EUA perdem 1. Se os EUA dispõem de pouco caixa, perder essa unidade pode comprometer o treino seguinte. O governo chinês pode preferir sacrificar a vantagem de hoje para ampliar a de amanhã.

O que muda quando os dois governos também querem enriquecer suas sociedades? A perda de receita chinesa passa a ter valor próprio. Além disso, o governo americano tem incentivo para sustentar o investimento de sua firma quando ela perde clientes. Os dois efeitos reduzem a atratividade de abrir para a líder nas condições abaixo.

### O que entra na renda de cada país

A decisão de valorizar a renda nacional é comum aos governos. A tradução contábil a seguir é uma proposta. Os consumidores das licenças estão em terceiros países e cada produtora pertence a residentes do seu país. Os preços pagos no exterior são receita líquida de custos variáveis. O comprador estrangeiro se beneficia da cópia e de preços menores. Esse excedente pertence ao seu país, que não escolhe a publicação neste exercício.

Sejam $w_i$ o caixa inicial do país produtor $i$, $\pi_i$ sua receita externa, $s_i$ a transferência e $I_i$ o investimento. O treino custa $I_i$ e gera retorno privado bruto de $2I_i$ em valor presente, como na etapa anterior. Tratamos o retorno como produto adicional para residentes, distinto da renda corrente de licenças. Descontando o caixa inicial, a renda nacional incremental é

$$
Y_i=\underbrace{(w_i+\pi_i+s_i-I_i+2I_i)}_{\text{valor da firma}}
      -s_i-w_i=\pi_i+I_i.
$$

O Tesouro paga o que a firma recebe. O custo adicional de arrecadar e aplicar recursos aparece separadamente. Cada governo escolhe a política que maximiza

$$
\boxed{G_i=q'_i-q'_k+\lambda_i Y_i-\frac{s_i^2}{2\kappa_i}},\qquad k\ne i.
$$

O primeiro termo mede posição tecnológica estratégica, sem incluir os retornos monetários que já estão em $Y_i$. O peso $\lambda_i\ge0$ converte uma unidade de renda em unidades do objetivo estratégico. Um $\kappa_i>0$ maior reduz o custo fiscal. Ambos os governos têm os mesmos objetivos, mas podem atribuir pesos diferentes a eles. O exemplo central usa o mesmo peso.

Esse recorte mede a parcela da riqueza nacional que varia no jogo. Se uma venda for doméstica, o preço deixa de ser uma entrada líquida para a sociedade e será preciso incluir o excedente dos compradores domésticos. A transferência não deve ser novamente debitada como perda integral de renda.

## 2. Os dois governos podem agir

Denote por $L$ a líder atual e por $S$ a seguidora, quaisquer que sejam os países. Suas capacidades são $q_L>q_S\ge P$, onde $P$ é a melhor cópia antiga. Escreva $d=q_L-q_S>0$ e $r=(q_S-P)/(q_L-P)$. A massa $M$ de compradores estrangeiros tem disposição a pagar uniforme em $[0,1]$ por unidade de capacidade. Cada firma oferece uma licença pelo conjunto de tarefas e cobra preço uniforme. A melhor cópia é gratuita.

Quando ambas retêm, o equilíbrio de preços da nota anterior dá receitas $R_L=4Md/(4-r)^2$ e $R_S=Mdr/(4-r)^2$. Se apenas a seguidora publica, a líder monopoliza o acréscimo sobre a cópia e recebe $R_m=Md/4$. Se a líder publica, todos podem executar as mesmas tarefas. A tabela indica a ordem líder, seguidora.

**Tabela 1. Licenças e tecnologia imediatamente após as decisões.** F retém e O publica. Os pares de receita medem recursos externos e as bases medem capacidade disponível para treino.

| Perfil | Receitas | Bases | Compensações mínimas |
|:---:|:---:|:---:|:---:|
| FF | $(R_L,R_S)$ | $(q_L,q_S)$ | $(0,0)$ |
| OF | $(0,0)$ | $(q_L,q_L)$ | $(R_L,0)$ |
| FO | $(R_m,0)$ | $(q_L,q_S)$ | $(0,R_S)$ |
| OO | $(0,0)$ | $(q_L,q_L)$ | $(R_m,0)$ |

**Sequência proposta.** Os governos anunciam simultaneamente contratos nacionais de retenção ou publicação. Cada oferta especifica transferências condicionais à publicação efetiva da rival. As firmas decidem simultaneamente se aceitam, com aceitação em empate. A recusa mantém a geração fechada sem pagamento nem segunda oferta. Após a publicação, as firmas precificam, os consumidores compram e as firmas investem. Há informação completa. Não se vende a próxima geração nesta janela. Adotamos retenção no empate entre políticas e a menor transferência ótima.

Para tornar a implementação explícita, os programas públicos de abertura garantem à firma, em cada contingência, a receita que perderia ao publicar. É o contrato mínimo de participação com benefício complementar nulo. Adotamos essa garantia como regra do jogo. A escolha da firma é ótima mesmo se só observar a publicação rival depois de aceitar. Com efeito, seu valor privado $x+\min\{x,\bar I\}$ cresce no caixa $x$. Em cada coluna de ação rival precisa apenas receber a diferença entre a receita se recusasse e a receita se aceitasse. Com ambas publicando, a líder que recusasse ganharia $R_m$, e a seguidora que recusasse ganharia zero. Reter exige apenas transferência não negativa.

Cada governo pode financiar também uma geração fechada. A transferência em uma contingência não altera a ação já contratada da rival. Como o gasto só determina o investimento próprio, há uma tabela de transferências ótimas para cada perfil. Selecionamos esses pagamentos inclusive nas contingências não realizadas. Essa seleção exclui ameaças fora do caminho que o equilíbrio de Nash irrestrito não excluiria. Resta um jogo simultâneo de duas ações entre governos. A solução caracteriza os equilíbrios puros com essa regra contratual.

## 3. Financiamento ótimo e decisão de fechar

Para cada país, normalize a computação por unidade de gasto por $H_i>0$. O investimento é $I_i=\min\{\bar I,w_i+\pi_i+s_i\}$. O nível seguinte é a base da tabela 1 mais $z_i(I_i)=\max\{0,g+\beta\ln(H_iI_i)\}$, com $z_i(0)=0$. A cópia permite usar a tecnologia e começar o próximo projeto a partir dela. A produção é avaliada em uma única janela.

**Subsídio.** Sejam $m$ o piso da tabela e $x=w_i+\pi_i$. O governo compara $s=m$ ao melhor gasto no ramo logarítmico,
$$
s=\max\left\{m,\min\left\{[\bar I-x]_+,
\frac{\kappa_i\lambda_i-x+
\sqrt{(x+\kappa_i\lambda_i)^2+4\kappa_i\beta}}{2}\right\}\right\}.
$$
Quando conservar a base pode ser ótimo, também compara o candidato $\max\{m,\min\{[\bar I-x]_+,\kappa_i\lambda_i\}\}$. De fato, antes do teto as derivadas dos dois ramos são $\beta/(x+s)+\lambda_i-s/\kappa_i$ e $\lambda_i-s/\kappa_i$. Os dois ramos são estritamente côncavos até o teto e, além dele, apenas o custo cresce. Basta maximizar cada ramo e escolher o maior valor. Com caixa nulo, exclui-se o logaritmo no ponto zero. Os exemplos têm $H_i=1$, $g=0$ e $w_i\ge1$, de modo que basta o ramo logarítmico.

**Ganho de abrir contra retenção.** Escreva $Z_i^p$ para o valor ótimo de $z_i(I_i)+\lambda_i I_i-s_i^2/(2\kappa_i)$ no perfil $p$. Se apenas $i$ publica em $p$, defina $K_i=Z_i^{FF}-Z_i^p$ e $D_k=z_k(I_k^{FF})-z_k(I_k^p)$. O primeiro termo é o custo interno líquido, excluída a perda de licença. O segundo mede o quanto a abertura reduz o progresso da rival, já considerando a reação de seu Tesouro.

$$
a=G_L^{OF}-G_L^{FF}=D_S-d-\lambda_L R_L-K_L,
$$
$$
b=G_S^{FO}-G_S^{FF}=D_L-\lambda_S R_S-K_S.
$$

Cada $D$ e $K$ é calculado para a mudança indicada na respectiva linha. A diferença $d$ aparece somente quando a líder abre. Compensar a empresa mantém seu caixa, mas não traz de volta a renda que viria do exterior.

**Prova do custo mínimo.** A firma que abre recebe $s=R_i+y$ com $y\ge0$. Se retiver, a transferência $y$ reproduz exatamente o mesmo caixa e investimento. A economia fiscal é $(R_i^2+2R_i y)/(2\kappa_i)$. Como o governo pode reotimizar ao fechar,
$$
K_i\ge R_i^2/(2\kappa_i).
$$
Esse custo fiscal e a renda externa perdida são objetos distintos.

## 4. O que acontece se as duas puderem abrir?

A condição para fechar contra uma seguidora que retém é
$$
\boxed{D_S\le d+\lambda_L R_L+K_L.}
$$
Ela compara a redução do avanço estrangeiro com a vantagem cedida, a renda de licença perdida e o custo líquido de financiamento. No jogo bilateral é preciso verificar também a resposta à publicação da seguidora.

**Uma sutileza dos contratos.** Se a líder já publica, abrir a versão inferior não acrescenta nenhuma tarefa. Mas a versão inferior mudaria o que a líder receberia se recusasse seu contrato. O piso de compensação da líder cai de $R_L$ para $R_m$. Isso pode reduzir o investimento dela. Da mesma forma, se a seguidora já publica e a líder decide abrir, o piso da seguidora cai de $R_S$ para zero.

Para a líder, sejam $D'_S=z_S(I_S^{FO})-z_S(I_S^{OO})$ e $K'_L=Z_L^{FO}-Z_L^{OO}$. Os ganhos de publicar contra uma rival que publica são
$$
a'=G_L^{OO}-G_L^{FO}=D'_S-d-\lambda_L R_m-K'_L,
$$
$$
b'=G_S^{OO}-G_S^{OF}=z_L(I_L^{OF})-z_L(I_L^{OO}).
$$
Na segunda linha, a seguidora enfrenta a mesma base, a mesma receita nula e a mesma transferência mínima nula. Só muda o treino rival. Como aumentar o piso não reduz a transferência ótima para o mesmo caixa, $b'\ge0$. O mesmo argumento de reprodução do caixa dá $K'_L\ge R_m^2/(2\kappa_L)$. Esse efeito da publicação redundante depende da regra contratual. Não é benefício tecnológico de divulgar duas vezes.

**Tabela 2. Equilíbrios em ações puras.** Seleção por retenção em indiferença contra uma ação pura. As condições vêm da interseção das duas melhores respostas.

| Perfil | Condição da líder | Condição da seguidora |
|:---:|:---:|:---:|
| FF | $a\le0$ | $b\le0$ |
| OF | $a>0$ | $b'\le0$ |
| FO | $a'\le0$ | $b>0$ |
| OO | $a'>0$ | $b'>0$ |

Em particular, **a líder fecha contra qualquer ação da rival** sob a seleção se $a\le0$ e $a'\le0$. Com desigualdades estritas, fechar é estritamente dominante. Para quaisquer probabilidades de publicação $p_L,p_S$, os ganhos esperados são $(1-p_S)a+p_Sa'$ e $(1-p_L)b+p_Lb'$. Cada país abre com certeza se seu ganho for positivo e retém se negativo. Em indiferença pode misturar. Num ciclo estrito sem equilíbrio puro, o equilíbrio misto tem $p_L=b/(b-b')$ e $p_S=a/(a-a')$. A tabela não pretende excluir equilíbrios adicionais sob indiferença.

**Um teste suficiente.** A seguidora investe em FO no máximo o que investiria em FF. Em ambos pode começar do mesmo caixa após repor a receita. Cada unidade adicional de apoio custa mais em FO. Logo $D'_S\le D_S$. Como $R_L\ge R_m$, basta que
$$
D_S\le d+\lambda_L R_m+R_m^2/(2\kappa_L)
$$
para a líder fechar contra as duas ações. É possível verificar esse teste sem resolver os pagamentos da líder.

## 5. Existe um ponto a partir do qual a líder fecha?

**Proposição.** Considere o ramo em que o treino alcança pelo menos a base mesmo sem apoio e sem licenças, isto é, $w_i>0$ e $g+\beta\ln(H_i\min\{w_i,\bar I\})\ge0$. Para parâmetros fiscais fixos, cada ganho da líder, $a$ e $a'$, cai estritamente com o peso nacional comum $\lambda$. O resultado também vale ao aumentar apenas $\lambda_L$, mantendo $\lambda_S$ fixo. Existe, portanto, um peso finito a partir do qual a líder fecha contra qualquer ação da seguidora.

**Demonstração.** Há três efeitos.

1. **Renda externa.** O custo direto cresce a uma taxa $R_L$ ou $R_m$, ambas positivas para $d>0$.
2. **Financiamento da líder.** Ao publicar, ela recompõe a licença perdida e paga mais por qualquer aumento adicional do caixa. Se a receita perdida é $R$, o custo extra de escolher $y$ acima do piso é $(R^2+2Ry)/(2\kappa_L)$, crescente em $y$. Comparando as escolhas ótimas, o investimento ao abrir é fracamente menor. Pelo envelope, a derivada de $K_L$ ou $K'_L$ em relação a $\lambda_L$ é a diferença entre os respectivos investimentos fechado e aberto, portanto não negativa.
3. **Resposta da seguidora.** Sem piso de publicação, com caixa $x$ antes do apoio e $k=\kappa_S$, seu investimento ótimo é
$$
T(x)=\min\left\{\bar I,
\frac{x+k\lambda_S+\sqrt{(x+k\lambda_S)^2+4k\beta}}2\right\}.
$$
Antes do teto, $\partial\ln T(x)/\partial\lambda_S=k/\sqrt{(x+k\lambda_S)^2+4k\beta}$, decrescente em $x$. No teto a resposta é zero e o maior caixa chega ao teto primeiro. Portanto $D_S=\beta\ln[T(w_S+R_S)/T(w_S)]$ não aumenta com $\lambda_S$. Em FO, o investimento da seguidora é o maior entre $T(w_S)$ e $\min\{\bar I,w_S+R_S\}$. Em OO é $T(w_S)$. Logo $D'_S$ tampouco aumenta.

Os termos são contínuos e as quedas do avanço americano são limitadas. O custo direto cresce sem limite. Assim, para encontrar o corte exato contra cada ação, use zero se o ganho já for não positivo em zero e, caso contrário, a única raiz positiva do ganho correspondente. O maior dos dois cortes garante fechamento contra qualquer ação. Não se precisa supor que as duas decisões de publicação mudem no mesmo ponto.

**Interpretação.** Se os EUA também valorizam a renda de seus residentes, a queda de caixa afeta menos seu treino em termos proporcionais, nas condições da proposição. Isso enfraquece um motivo para a China abrir. A propriedade refere-se aos incentivos contra ações rivais dadas. Para prever o perfil de equilíbrio, ainda se usam as melhores respostas da tabela 2.

### Onde entram as tarefas complementares do O-Ring

Um processo pode exigir ler uma fatura, reconciliar os pagamentos e detectar uma fraude. Se ainda é preciso manter uma equipe para a última tarefa, completar essa etapa pode valer mais que automatizar uma tarefa isolada. A demanda atual atribui valor ao conjunto de tarefas por uma única escala. Não explica quais combinações liberam uma atividade completa.

Uma próxima peça pode distinguir a capacidade técnica $q$ do valor comercial $v(q)$. Como exercício de limiar, se completar a etapa indispensável em $q^*$ economiza um custo $J>0$, tome
$$
v(q)=q+J\,\mathbf 1\{q\ge q^*\}.
$$
Sob a mesma disposição a pagar proporcional e tarefas aninhadas, subtrair $\theta v(P)$ preserva a solução dos preços. Calcule as receitas usando $v(q_L)-v(q_S)$ e $[v(q_S)-v(P)]/[v(q_L)-v(P)]$. Preserve as capacidades técnicas na produção, na cópia e na vantagem estratégica $d$. Se só a líder cruza o limiar, a renda protegida pode ser grande mesmo quando $d$ é pequeno. Se a cópia pública já cruza o limiar, esse bônus comum desaparece das diferenças. Esse exemplo identifica onde introduzir a complementaridade. Ainda falta derivar o valor de completar o processo a partir das tarefas, inclusive do trabalho humano que continua necessário.

## 6. A mesma China abre e depois fecha?

**Sim, em duas escolhas encadeadas de uma janela.** Fixe os parâmetros de cada país. A China dispõe de caixa 9 e $\kappa_{CN}=3$. Os EUA dispõem de 1 e $\kappa_{US}=0{,}1$. Os dois valorizam a renda com $\lambda=0{,}1$. Nas duas janelas $M=24{,}5$, $\beta=4$, $\bar I=14$, $g=0$ e a produtividade do hardware é igual a 1. Os exemplos são sintéticos.

**Tabela 3. Capacidades depois do treino e valor para o governo chinês.** Os EUA retêm nas duas janelas. Cada linha compara uma escolha chinesa contra essa ação americana, com transferências reotimizadas. O valor do governo inclui renda e custo fiscal. A escolha de equilíbrio está em negrito.

| Janela | China | Receita chinesa | Subsídio chinês | Nível chinês | Nível americano | Valor chinês |
|---:|:---|---:|---:|---:|---:|---:|
| 1 | Reter | 2,294 | 1,256 | 19,119 | 19,679 | 0,662 |
| 1 | **Abrir** | 0 | 2,294 | 18,697 | 17,891 | 1,058 |
| 2 | **Reter** | 8,311 | 0 | 29,253 | 22,347 | 9,138 |
| 2 | Abrir | 0 | 8,311 | 29,253 | 19,791 | −0,649 |

**Primeira escolha.** Com capacidades 9 na China e 10 nos EUA, sem cópia anterior, a China financia a publicação. Seu investimento cai de 12,551 para 11,294. O investimento americano cai de 11,243 para 7,191. A China termina à frente. Se retivesse os pesos com o subsídio fechado ótimo, continuaria atrás.

**Segunda escolha.** A cópia pública vale 9. As capacidades iniciais são as obtidas na linha de abertura da primeira janela, sem arredondar. Os países conservam seus parâmetros e renovam os caixas independentes. A nova líder já consegue financiar o teto com as licenças. Publicar diminui o avanço americano, mas exigiria compensar uma receita de 8,311. O ganho de abrir é negativo tanto contra retenção americana (−9,787) quanto contra abertura americana (−2,214). Fechar é estritamente dominante para a China neste estado.

**O que se demonstrou.** Este exercício encadeia dois governos de uma janela por país, com os mesmos objetivos e sem antecipação. A tecnologia acessível ao fim do primeiro treino é a base do novo projeto. Os números são níveis em unidades sintéticas. Não representam contagem literal de tarefas. A sequência não resolve a escolha inicial de um governo que antecipa as decisões futuras.

### O que muda por causa da renda, isoladamente?

Para separar o efeito da renda do alto custo de compensação, volte ao exemplo inicial com $P=8$, $q_L=10$, $q_S=9$ e torne o apoio chinês muito barato, $\kappa_{CN}=100$. Sem reação fiscal americana e com os EUA fechados, o ganho chinês é $4\ln 2-1-0{,}32-8\lambda$. A China fecha a partir de $\lambda\simeq0{,}181574$.

Com ambos ativos e $\kappa_{US}=0{,}1$, o ganho contra retenção zera em $\lambda\simeq0{,}090932$. Os EUA retêm nos exemplos. Com peso 0,05 a China publica. Com 0,10 ela fecha contra as duas ações. Se o apoio americano for menos custoso, $\kappa_{US}=1$, a China já fecha mesmo com peso zero. O efeito da renda pode ser decisivo sem ser necessário em todos os casos. Os cortes dependem das unidades e dos parâmetros escolhidos.
