# Auditoria adversarial da reversão do financiamento

**18/12/2026 · Veredito PASS para a proposição candidata e suas duas construções.** Encontrei uma região aberta relativa às primitivas admissíveis na qual as cinco comparações estritas valem simultaneamente para toda tripla com a mesma referência fechada. A demonstração do retângulo admite ainda uma verificação algébrica independente da interpolação, abaixo. Não encontrei contraexemplo no domínio anunciado.

**Jogo e referência.** Jogo sequencial bilateral de informação incompleta com coordenação entre compradores atomísticos. O critério é a racionalidade sequencial com previsões corretas e comuns dentro de cada regime, conforme o modelo e A.1–A.4 de [ia_diffusion.Rmd](../ia_diffusion.Rmd). A referência numérica é A.7. A prova usa indução retroativa, pontos fixos por continuidade e comparações de conjuntos. Não requer seleção por ruído, contração nem probabilidades sobre raízes.

## Escopo e identificação

Arquivos lidos e SHA-256 conferidos na revisão.

| Objeto | SHA-256 |
|---|---|
| [Nota de prova](../model/ia_reversao_financiamento.tex) | c17a4cfc8569d05f49060e4c585116bf5459d0b6a42750f6c43284314bebe96c |
| [Artigo](../ia_diffusion.Rmd) | fca4074c8ea48545c01e0da3e57eefb1381407c1f72c02920c6cf1cdf5800533 |
| [Certificado](2026-12-18_ia_reversao_certificado.md) | 8815c0bf46fe1765eab1883c67d7c6d895e1a6598daa4fe49d3c88dbf1c79ec4 |
| [Gerador](../model/ia_reversao_certificado.py) | 9e519bc4bc42f92f1fdb92a42e4096421c3c4ff70e47ea815b1f389c08c4794b |

Revisão analítica independente da fase 3 de game-theory-audit. Inspecionei o gerador e seu resultado em disco, sem executar código analítico, reproduzir os dezoito coeficientes individualmente ou compilar o PDF. Os decimais nas contas abaixo são exatos e usam ponto por legibilidade algébrica. Os exemplos são sintéticos.

## Checklist de condições e desvios

| Etapa | Parecer e teste adversarial |
|---|---|
| Compras nas duas datas | **Passa.** Com \(g=B_j-x\), a diferença entre começar nos EUA e na China é \(g+(1-q)[\max(g+h,0)-\max(g,h)]-qh\). É negativa para \(g<-h\), positiva para \(g>h\) e igual a \((2-q)g-qh\) entre os extremos. O corte dá \(n=B_j-hq/(2-q)\). Cada firma pode trocar livremente e não altera a base por desvio unilateral. Empates têm massa zero. |
| Composição e informação | **Passa.** Na alocação por corte as firmas repetem com acesso e a perda total pela suspensão é \(n(B_j+h-n/2)\). A.1 especifica as crenças para bases inesperadas e, fora dessas alocações, manda usar a clientela efetivamente exposta e a perda correspondente. A nota só usa \(m_2n\) para bases por corte em \(I_j\). |
| Exceção e alinhamento | **Passa.** Após falha, apenas \(m_2n\) pode ser perdido. Concede-se exceção se \(Z\le m_2n\). O custo de falhar é \(D=\mathbb E\min(Z,m_2n)\). A minimização estritamente convexa do parceiro dá \(a=\min(1,p\mathcal L/c)\) se há exigência e zero em caso contrário. Independência dos choques e revelação tardia de \(Z\) são essenciais. |
| Washington | **Passa.** O desvio de serviço ordinário para certificação rende \(\beta a-(1-a)D\). No empate mantém-se o ordinário. A opção em \(U\) já inclui o custo de falha. Descontar a perda de margem outra vez mudaria a preferência. A regra anterior é imposta e vinculante antes da oferta. Somente a exigência fica fixada por realização eleitoral. |
| Oferta e recusa | **Passa.** O desenvolvedor aceita \(\tau\ge R\). Pagamento maior não melhora o resultado, mesmo quando \(\phi=0\), pois o desempate seleciona a menor oferta aceita. Recusa e ausência de oferta induzem a mesma previsão fechada. A publicação custa \(C=(1+\phi)R>0\) à China. |
| Raízes e desvios entre continuações | **Passa.** As previsões só dependem do regime de acesso. Mudar a oferta dentro do mesmo regime não permite selecionar uma raiz diferente. A regra contrafactual mantém a mesma referência fechada. Sob a restrição de A.2, a raiz de frequência imposta é única porque a razão de acesso exigida por comprador cresce estritamente e a oferecida não cresce. Não se transfere essa unicidade para o jogo discricionário. |
| Quantificadores | **Passa.** A prova exige as quatro margens estritas em cada tripla admissível. A decisão de publicar e os efeitos da publicação ocorrem no mesmo par discricionário. Uma expansão possível em outro par não satisfaria o teste. |

## Caracterização e empates

Na nota, linhas 30–55, a participação forçada deve ser única em cada regime para usar um só \(\alpha_O\) no contrafactual. As duas construções demonstram essa hipótese. Sob exigência certa em \(F\) e ausente em \(O\) nas raízes discricionárias, \(V_F=\alpha_F[\mu-T_F(r_F)]\ge0\) e \(V_O=0\). Assim \(U_O>U_F\) implica \(B_O>r_F\). A redução do alinhamento vale \(\alpha_F>0\). As duas preferências chinesas exigem \(\alpha_F-\alpha_O<C/v<\alpha_F\), com \(C/v>0\). O comprimento em unidades de custo é \(v\min(\alpha_F,\alpha_O)\).

- No limite inferior positivo, Pequim retém por desempate sob a regra anterior e perde a preferência estrita pela retenção.
- No limite superior, Pequim retém também sob discricionariedade. A igualdade no limiar da preferência americana dá indiferença.
- Um empate eleitoral extremo tem probabilidade zero pela continuidade de \(G\). A caracterização interpreta certeza e ausência em probabilidade. Sobre o retângulo certificado, até os testes de suporte relevantes são estritos.
- Se \(v=0\), o financiamento é impossível. A nota restringe o teste normalizado a \(v>0\).

## Construção com exceção sempre cara

Nas linhas 60–99, \(m_2n<2\) em ambos os intervalos, logo \(p=1\), \(D=n\) e a razão de A.2 é zero. O máximo da perda é \(0.28875<0.4125\). A substituição de \(n=1/2\) em \(F\) dá \(\mathcal L=0.275\), \(a=2/3\), \(Q=1/3\), \(hf(Q)=0.05\) e \(T=1/4\). O resíduo forçado é positivo abaixo da única raiz. Uma redução da frequência não pode gerar raiz ali. Acima e na raiz, \(T_F\le0.25<0.26\) força a exigência. Em \(O\), \(T_O\ge0.4125/0.51-0.52>0.28\) elimina a exigência. A monotonicidade dos dois limiares segue de \(0.4125<2(0.51)^2\).

A concessão forçada aberta é ao menos \(0.17145/0.4125>0.40\). Portanto \(2/3-\alpha_O<0.40<2/3\). O aumento de participação é \(0.02\), a redução de alinhamento é \(2/3\) e o ganho americano é \(0.04-(2/3)0.02=2/75\). Nenhuma outra raiz discricionária sobrevive. A massa pontual em 2 fica estritamente acima de todos os cortes de exceção.

## Construção da Tabela 1 e teste independente dos sinais

Nas linhas 104–139, \(p=1-n\), \(D=n-n^2/2\) e \(0<a<1\) em ambos os intervalos. A razão de A.2 é um. O resíduo forçado tem sinais \(+,-\) nos extremos \((0.200,0.201)\) e \((0.110,0.112)\), respectivamente. Como \(\mathcal L\) cresce e \(p\) decresce, limites conservadores usam \(p\) de uma ponta e \(\mathcal L\) da outra. Obtêm-se \(0.23<\alpha_F<0.241\) e \(0.13<\alpha_O<0.15\). Isso dispensa supor monotonicidade do produto.

A inversão de A.4 é válida sobre \([r,B]\). Multiplicar \(M-b\) por \((h+B-n)Q\ell>0\) dá exatamente \(P_b\) da nota, com grau máximo \(4+1+3=8\). A transformação fracionária leva \(t\ge0\) a \([l,B)\). O coeficiente líder da expansão com potência oito é \(sP_b(B)\). O gerador implementa os fatores de Lagrange com frações, verifica a identidade nos nós e em dois pontos extras e testa o coeficiente líder. O arquivo apresenta nove frações positivas por intervalo, sem subdivisões. As avaliações abaixo de \(r\) são extensões algébricas sem significado de frequência.

**Conferência manual independente.** Defina \(H=(D+e+b)(1-n)\ell-c(1-n/2)\), de modo que \(P_b=-H(h+B-n)(1-a)+0.2(B-n)\ell\).

Em \(F\), ponha \(z=n-0.20\in[0,0.07]\) e \(b=0.625\). Por expansão,

\[
H=0.02772-0.30295z-0.2885z^2+0.765z^3-0.25z^4
\ge H_0=0.02772-0.30295z-0.2885z^2>0.
\]

Como \(1-a\ge0.76-0.537z>0\), segue

\[
-P_b\ge H_0(0.23-z)(0.76-0.537z)-0.2(0.07-z)(0.33-0.5z)
>0.00022-0.005z+0.13z^2>0.
\]

A segunda desigualdade vem dos coeficientes constante, linear e quadrático maiores que \(0.00022,-0.005,0.13\), respectivamente, e da soma dos dois termos restantes, ao menos \(z^3(0.09-0.16z)\). O último trinômio tem discriminante negativo.

Em \(O\), tome \(z=n-0.11\in[0,0.10]\) e \(b=0.640\). Agora

\[
H=0.0146838825-0.2438905z-0.4196z^2+0.825z^3-0.25z^4
\le0.0147-0.243z.
\]

Para \(H<0\), \(P_b>0\) diretamente, inclusive em \(B\). Para \(H\ge0\), use \(1-a\le1\) para obter

\[
P_b\ge0.2(0.10-z)(0.315-0.5z)-(0.0147-0.243z)(0.26-z)
=0.002478+0.00488z-0.143z^2>0.
\]

Logo a inversão elimina inclusive tangências e deixa somente \(r_F\) e \(B_O\) sob discricionariedade. Em todo o retângulo fechado temos \(\alpha_F-\alpha_O<0.111<0.12\), \(\alpha_F>0.23\), \(B_O-r_F>0.009\) e \(D(r_F)>0.18\). O ganho americano excede \(0.018-0.241(0.64)+0.759(0.18)=0.00038\). Pequim e Washington têm as preferências estritas anunciadas até nas bordas. A cota não estima a menor margem efetiva.

## Perturbações, conjuntos e tentativas de refutação

Nas linhas 148–167, para cada \(x\in E_F\) há ao menos uma solução aberta \(u\) com frequência imposta \(\pi_F(x)\) e uma solução aberta \(y\in E_O\). A continuidade conjunta dos três resíduos dá um conjunto compacto de triplas. A exigência de queda estrita do alinhamento é redundante quando \(v[A_F(x)-A_O(y)]>C>0\). As outras quatro comparações não podem ser substituídas pela combinação de extremos favoráveis de triplas diferentes.

O argumento usa **semicontinuidade superior no ponto de referência**. Uma sequência de violações teria uma subsequência com a mesma margem não positiva e triplas convergentes. Os limites respeitam os intervalos móveis. Nos dois exemplos, nenhum corte limite \(m_2n\) é átomo de \(Z\), inclusive nas pontas. Isso garante a convergência de \(p\) por aproximação dos cortes móveis pelos dois lados. O integrando truncado em \(D\) é limitado localmente e Lipschitz no corte. Como \(p>0\) e \(0<a<1\) no limite, \(T\) converge. A continuidade da distribuição eleitoral limite dá convergência de \(\pi\), inclusive no resíduo de frequência imposta. A tripla limite resolve os três resíduos.

Para leis eleitorais variáveis, a convergência fraca com convergência dos primeiros momentos absolutos garante integrabilidade uniforme. Como a opção é limitada por \(\beta\), seus valores convergem por truncamento. Assim a mesma margem seria não positiva no limite, uma contradição. A topologia especificada é metrizável e a prova sequencial basta. A razão monotônica de A.2 e o suporte uniforme eleitoral podem falhar nas economias vizinhas. A prova de abertura não os reaplica.

Tentei invalidar a inferência permitindo novas raízes, mudando a composição após um desvio individual, oferecendo mais para trocar a previsão aberta, permitindo exceção após falha e usando empates nos extremos. Os dois últimos mecanismos já entram explicitamente nos testes. Os demais são cobertos pela compactação das triplas ou pelas hipóteses atomísticas e de previsões comuns. Uma distribuição com átomo no corte limite poderia quebrar a passagem de \(p\) ao limite. Esse caso não ocorre nas duas construções.

## Questões e recomendações

**Críticas ou médias.** Nenhuma para o enunciado e o domínio examinados.

**Menores.** Na linha 32, explicitar que a unicidade usada na tabela cobre também a continuação aberta sob exigência obrigatória. Na linha 24, se o enunciado for separado do restante da nota, acrescentar “com a mesma referência fechada e sob a topologia relativa descrita na prova”. Na linha 165, nomear a semicontinuidade superior ajuda a evitar uma leitura como continuidade de cada ramo.

**Limites.** A garantia permite novas raízes e não exige preservar a dissuasão completa nas vizinhanças. A prova não demonstra que existam múltiplas raízes dentro de cada vizinhança, nem identifica a maior região. A comparação com regra imposta não estabelece que Washington escolheria se comprometer a segui-la. A preferência americana é ex ante, sem veto. Não há inferência de prevalência empírica ou avaliação de novidade nesta revisão.

## Viabilidade de formalização em Lean 4

| Componente | Dificuldade | Estratégia |
|---|---|---|
| Testes de financiamento, empates e ganho americano | Baixa | Ordem em corpos, positividade, field_simp e linarith |
| Construção manual, margens e sinais do retângulo | Baixa a média | Identidades com ring, norm_num e desigualdades com nlinarith após fornecer produtos não negativos |
| Unicidade de frequência fixa, exclusão de raízes e triplas | Média | Monotonicidade em intervalos, valor intermediário e conjuntos compactos |
| Abertura condicional à convergência dos resíduos e valores | Média | Subsequências em cubo compacto e continuidade sequencial |
| Leis variáveis e opções, jogo extensivo completo | Alta | Formalizar cortes móveis, truncamento, integrabilidade uniforme, histórias e desvios atomísticos |

Sugiro formalizar primeiro as quatro margens e as desigualdades polinomiais em Lean. A etapa probabilística pode ficar como lema separado com hipóteses explícitas de convergência. Nenhuma prova Lean foi executada.
