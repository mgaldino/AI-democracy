# Difusão de IA e coerção econômica | Decisões sobre o parecer

## Estado

O [artigo](../../ia_diffusion.Rmd) de [17 páginas](../../output/pdf/ia_diffusion.pdf) incorpora 17 dos 19 comentários do parecer formal. Após os quatro ajustes iniciais, Manoel aprovou os blocos 1 a 6 e 8 e as sugestões T3 e X3. Ver [diff desde a versão 37b08dc552cf](2026-12-18_ia_diffusion_parecer_final.diff). O bloco 7 (D4 e T8) foi reservado porque o autor considera retirar a seção. Mantidas as duas seções empíricas, com mudança apenas nos cabeçalhos da Tabela 3. A retirada não foi decidida. Preservadas as [decisões de modelo](2026-12-14_preferencias-marginais-e-abertura.md#estado) sobre multiplicidade, motivação de $Z$ e decisão de publicação de Pequim.

**Resultados e escopo.** A abertura explicita a condição de ganho comercial e o momento da eleição. O exemplo da p. 2 e A.5 mostra a queda de 40% para 35% mesmo com publicação e dissuasão. A Proposição 2 reúne os parâmetros da comparação e situa a mudança de faixa em $\mu=1{,}80$. O intervalo estrito de T3, dados publicação, $w_H=0$ e $g>0$, é $g/(d+g)<w_L<(g+s)/(d+g+s)$. Os limites com a tecnologia da Tabela 2 são aproximadamente 34,89% e 70,18%. A fração precisa ser atingível com $N$ mercados e o intervalo não implica financiamento. Ver [contas já registradas](../review-formal-model/aeac0f15a667/checks.md) e [limites](../../figures/ia_mu_limites.csv).

**Conferência.** Revisão independente do diff e dos resultados afetados, seguida de inspeção visual independente das 17 páginas. O [pacote atualizado](../../output/ia_diffusion_fontes.zip) contém os mesmos insumos, salvo o Rmd. Em diretório limpo, criar `output/pdf` e `tmp/pdfs/ia_diffusion` e executar `LC_ALL=en_US.UTF-8 Rscript --vanilla model/render_ia_diffusion.R`. Reprodução conferida por igualdade do texto extraído e das 17 páginas rasterizadas a 1250 px. Nenhuma alteração nos scripts R revisados, dados ou figuras. Sem nova estimação, experimento, envio ou publicação.

SHA-256 da versão atual

~~~
dba30e3f1db6050abddc4e62db2c14b2de79b7ed37a71947cde5deed47e2c5dc  ia_diffusion.Rmd
e713221a2c33c423cc686b0e8d15470e271dfdb8e1507db8a813d8d8d12abc0c  output/pdf/ia_diffusion.pdf
60a24661100e315c8f459d9d926c088fe12004e4d20a0541ca6a6e180618e392  output/ia_diffusion_fontes.zip
~~~

**Edmans, segunda rodada.** [Síntese em PDF](../../output/pdf/ia_diffusion_carta_edmans_2.pdf) e [carta com os três pareceres completos](../../reports/edmans_review_ia_diffusion_2026-12-18_2/carta_editorial.md). Leitura independente de contribuição (8,0), execução (8,2) e exposição (8,5). Julgamento editorial simulado de 8,1/10, revisão menor condicionada à interpretação do benefício após o corte. A [primeira rodada](../../reports/edmans_review_ia_diffusion_2026-12-18/carta_editorial.md) avaliou dez páginas, 7,5/10, revisão maior. Não confundir com a revisão de modelo formal da versão aeac0f15a667. Os pareceres são recomendações. O manuscrito permaneceu intacto após a segunda avaliação.

**Retomada.** Manoel pediu para entender por que uma firma contrataria o serviço americano se soubesse que o corte é certo. A [nova sessão de discussão](codex://threads/01a28a63-cba6-7453-8056-6e821bc0b37e) começa por essa questão. Separar o teste contrafactual de corte certo da probabilidade de equilíbrio e o benefício líquido de ter contratado nos EUA daquilo que a firma poderia obter escolhendo a alternativa chinesa desde o início. Nenhuma alteração do modelo foi solicitada.

**Próximos passos para discussão com Manoel, em ordem.**

1. Ler a carta e o [parecer de execução](../../reports/edmans_review_ia_diffusion_2026-12-18_2/parecer_execution.md) junto das pp. 3 e 12. Discutir o que a firma preserva quando há suspensão. Migração sem qualquer ganho residual exigiria rever a demanda. Nenhuma interpretação nova foi adotada.
2. Distinguir a ampliação do ganho em B na Tabela 2 da mudança de sinal bilateral na Figura 2. Consultar pp. 1–2 e 5–8, depois os pareceres de contribuição e exposição.
3. Decidir se ficam a análise descritiva da p. 9 e a proposta de experimento da p. 10. A menção de retirada pelo autor não autoriza excluir o texto. A vinheta da seguradora sem cópia também envolve cobertura parcial.

Para reproduzir o PDF da síntese a partir da raiz do projeto, usar o comando abaixo. Os três pareceres integrais estão no Markdown, após o delimitador.

~~~sh
sed '/^<!-- PARECERES -->/,$d' reports/edmans_review_ia_diffusion_2026-12-18_2/carta_editorial.md | pandoc -f markdown -V lang=pt-BR -V papersize=a4 -V geometry:margin=25mm -V fontsize=11pt -V fontfamily=mathpazo -V colorlinks=true -o output/pdf/ia_diffusion_carta_edmans_2.pdf
~~~

## Registro anterior à decisão sobre os oito blocos (37b08dc552cf)

Os quatro ajustes iniciais foram implementados antes da discussão abaixo. Os hashes ao fim deste registro e as pendências da pauta original são históricos.

**Ler na retomada.** [Decisões do modelo](2026-12-14_preferencias-marginais-e-abertura.md#estado), [artigo atual](../../ia_diffusion.Rmd), [PDF](../../output/pdf/ia_diffusion.pdf), [mudanças aprovadas](2026-12-18_ia_diffusion_quatro_ajustes.diff), [parecer e relatórios originais](../2026-12-18_review-formal-model_ia_diffusion_17p.md) e [adjudicação por ID](../review-formal-model/aeac0f15a667/adjudication.md). Os localizadores do parecer remetem à versão anterior aeac0f15a667, também de 17 páginas, preservada no [pacote da revisão](../../output/ia_diffusion_parecer_17p_fontes.zip). A avaliação 8,5/10 e o contrato antigo pertencem àquela versão. Não confundir com o parecer anterior de 12 páginas ou com paper.Rmd.

**Escolhas mantidas.** A contribuição central é a mudança em direções opostas na escolha do fornecedor da mesma tarefa por empresas de países com as mesmas condições econômicas e tecnológicas. Varia apenas o valor médio de uma concessão adicional para Washington. Não abrir seleção de raízes. A alternativa A restringe as comparações principais à unicidade sob ambas as políticas e apresenta multiplicidade separadamente. Apenas Pequim decide a publicação, com custo mundial pago uma vez. Washington escolhe a certificação e a exceção por parceiro. Os mapas são descritivos. Não há autorização para experimento, envio ou publicação.

### Quatro decisões aplicadas

1. **D3, pp. 8 e 17.** Mantido o Corolário 2 geral, pois a resposta pode ser indispensável também partindo da estagnação mundial. Acrescentada a condição necessária e suficiente de contração mundial estrita seguida de expansão, sem mudar os sinais nacionais estritos, dada a publicação. Exige $g>0$ e $(w_M+w_H)g<w_Ld<(w_M+w_H)g+w_Ms$. Demonstração em A.9. A Tabela 2 já satisfaz o critério.
2. **X1, p. 8.** Explicado por que mudar $\mu_B$ de 1,50 para 1,38. As firmas assinam os mesmos contratos, mas o saldo de Washington passa de −0,0248 a +0,004 e Pequim ganha 0,024 em ambos. Não inferir que a coincidência de preferências ocorre em toda a região de expansão.
3. **D1, pp. 1 e 10.** A cópia da seguradora reduz seu prejuízo se houver corte. A disponibilidade ampla pode dissuadir Washington e beneficiar até firmas sem cópia. A menor exposição agregada é própria do exemplo. O caso com perda 0,36 na p. 6 permite o contrário.
4. **T1 e X4, pp. 1–2, 4–5 e 15.** Identificar $n$ com a parcela que assina e $n(1-q)$ com a parcela esperada de todas as firmas que recebe o serviço. Sob publicação e exigência obrigatória, com perda aberta 0,30, a primeira sobe de 40% para 40,82% e a segunda cai de 21,76% para 20,16%. Exemplo em A.7. Esta aprovação dizia respeito ao ponto 4 da resposta em chat. O limite da previsão de dissuasão (T2) e o recorte das regiões (X2), também agrupados sob o número 4 no PDF do parecer, ficam para discussão.

### Pendências para discussão, em ordem sugerida

Os 19 comentários originais se distribuem em cinco já atendidos, doze a discutir nos oito blocos abaixo e dois opcionais. A adjudicação anterior não deixou questões sem veredicto. Pendência aqui é decisão do autor sobre o texto, não falha comprovada em prova.

1. **T2 e X2, resumo e introdução, p. 1.** Em que termos limitar a previsão de que dissuadir atrai compradores? A economia de perdas precisa superar o efeito competitivo. No exemplo bilateral intermediário, mudar só $b_O$ para 0,35 mantém o financiamento e a dissuasão mas reduz a parcela de 40% a 35%. Considerar remeter ao exemplo ou incluir a condição econômica. Limitar também os três intervalos à família e à unicidade da Proposição 2, sem ignorar as duas faixas de multiplicidade.
2. **D2, p. 3.** A motivação de $Z$ por pressão doméstica está decidida. Resta decidir se explicar o que os defensores da contenção observam sobre a falha e a manutenção do serviço. Com exceção sempre gratuita a ameaça perde eficácia.
3. **T6, pp. 4–8 e 16.** Tornar a Proposição 2 autossuficiente quanto aos parâmetros comuns e destacar que os limites se movem com a perda aberta. A Figura 3 usa 0,36 e a Tabela 2 volta a 0,25. Com 0,25, a média 1,80 ainda é intermediária. Com 0,36, cai na faixa de multiplicidade aberta.
4. **T7, pp. 3 e 12.** Especificar que a distribuição transversal de tipos na massa de firmas é uniforme. Uma marginal uniforme para cada firma, sozinha, não garante a massa realizada.
5. **T4, X5 e T5, pp. 4–5, 8 e 12–17.** Separar os símbolos locais $d,s,L$ dos usos na agregação e nos limites políticos. Explicitar $q_F(n_F)$ e $q_O(n_O)$ na identidade inicial e distinguir os pontos em que os critérios avaliam as perdas.
6. **X7, p. 8.** A explicação de 49,82% condicional à abertura e 51,40% sob retenção antecipada consta do fim da página. Decidir se deve acompanhar diretamente a nota da Tabela 2 para uso isolado.
7. **D4 e T8, pp. 9–10.** Discutir qual evidência de pedidos anteriores, capacidade operacional e mudança na certificação distingue mecanismos entre países. Na proposta de randomização da oferta de ajuda, definir cobertura, composição dos grupos e condições para um efeito privado. Não tratar o contraste como identificação da dissuasão.
8. **X6, p. 9.** Levar os eventos binários da nota aos cabeçalhos da Tabela 3, distinguindo ganho moderado ou grande no tráfego e participação do DeepSeek acima de 5%.

**Opcionais sem defeito correspondente.** T3 sugere o intervalo explícito da fração de compradores em mercados de baixa valoração quando não há grupo alto. O enunciado geral aprovado no ponto 1 já incorpora o critério conjunto. X3 sugere antecipar a eleição na vinheta. O timing já está na Figura 1. Não tratar essas duas opções como correções necessárias.

### Verificação

Conferência científica independente dos quatro ajustes e inspeção visual das páginas 1, 2, 4, 5, 8, 10, 15 e 17. Conferido o diff. Ver [contas já verificadas](../review-formal-model/aeac0f15a667/checks.md). Sem alteração de parâmetros, gráficos, bases ou scripts de análise. Sem nova estimação ou execução do experimento. O vídeo e os pareceres originais não foram alterados.

O [pacote do artigo](../../output/ia_diffusion_fontes.zip) preserva os demais insumos. A partir da raiz extraída, criar output/pdf e tmp/pdfs/ia_diffusion e executar Rscript --vanilla model/render_ia_diffusion.R. O renderizador foi revisado antes da execução. A reprodução isolada gerou o mesmo texto extraído e as mesmas 17 imagens a 1250 px. Não foi necessário rodar coleta ou análise R.

SHA-256 da entrega

~~~
37b08dc552cfce476fed3062877a9c763c31f53757308688e965dabcd3ad2068  ia_diffusion.Rmd
c1a48d5c308182e5e550d600dbb79ed522f4017aed63b9c3252bcec812f3ecc1  output/pdf/ia_diffusion.pdf
dbe68ca490e83b982d98c5f8c68bc1cc022eb12145abdc9565c034ee1e80bb71  output/ia_diffusion_fontes.zip
~~~
