# Duas datas e experiência comum na difusão de IA

## Estado

**Concluído e aprovado sem ressalvas.** A decisão de Manoel registrada em [Estado](2026-12-14_preferencias-marginais-e-abertura.md#estado) foi implementada no [artigo de 20 páginas](../../output/pdf/ia_diffusion.pdf), [fonte](../../ia_diffusion.Rmd) e [pacote de reprodução](../../output/ia_diffusion_fontes.zip). [Diff desde a versão de uma margem](2026-12-18_ia_diffusion_duas_datas.diff). A especificação substitui a versão de 19 páginas com fonte ab1b8beffbcd. Não houve modificação de paper.Rmd, envio externo ou publicação.

**Nova Proposição 1, p. 5 e A.2, p. 15.** [Demonstração comunicada pela conversa lateral e consolidada antes da incorporação](../../model/ia_duas_necessidade.md). Com $Z$ uniforme em $[0,1]$ e $m_2=1$, a participação sob frequência constante $\lambda$ é única, estritamente crescente em $B$ e fracamente decrescente em $\lambda$, mesmo com saturação. Para qualquer par de continuações discricionárias, $n_O\ge n_F$ implica $\pi_O(n_O)<\pi_F(n_F)$. A redução não basta. Em $\mu=0,62$ a frequência cai de 81,19% a zero e a participação cai de 22,01% para 21%. Em cada país congelar por resultado da eleição a decisão do equilíbrio fechado considerado fixa uma frequência constante. Manter uma função não constante do tamanho da base é outro exercício. Para $p$ contínua geral, o teste da p. 6 sob unicidade compara os dois riscos na mesma base. A necessidade de inverter um sinal nacional vale para a participação nas compras iniciais. A comparação de frequências nas respectivas bases para qualquer par usa as hipóteses da Proposição 1.

**Mapa do restante.** Proposição 2 na p. 7, raízes e extremos interiores sem pressupor monotonicidade. Proposição 3 nas pp. 8–9, alvo de perda política, máximo verificável e publicação efetiva. Corolário 1 na p. 10, custo único mundial e inversão nacional. Discussão empírica e experimento nas pp. 11–12. Cálculos ilustrativos e parâmetros em A.7, pp. 19–20.

### Escopo e escolhas

O modelo substitui a perda fixa por cliente por uma escolha de fornecedor em duas datas. Usar o serviço americano hoje produz valor mesmo sob certeza de suspensão amanhã. A troca é imediata e gratuita. A firma perde o retorno à experiência de repetir o fornecedor. A opção de mudar esse retorno entre políticas foi descartada porque publicar a alternativa chinesa por si só não torna transferível a experiência da firma com a tecnologia americana. A publicação só reduz $B$. O parâmetro $h$ é comum e a meia largura eleitoral é $e$.

Mantidas a separação entre controle político e adoção, a pressão doméstica como motivação do custo da exceção, a publicação apenas por Pequim, a alternativa A e a comparação de países que só diferem em $\mu$. A primeira margem compõe a renda ex ante, mas já foi recebida antes da decisão de cortar. Maior adoção implica risco menor e lucro maior. Descartou-se a reversão mundial com todos os sinais nacionais preservados, incompatível com a queda em todos os mercados sob a regra anterior. O tratamento no experimento muda a alternativa nas duas datas. A ajuda ao controle só chega depois da segunda escolha para preservar o contraste privado $-d$.

### Revisão e verificações

- [Contrato analítico de duas datas](../../model/ia_duas_proposicoes.md). Revisão independente com devils-advocate. REVISE em 77ac6158de4c, PASS sem ressalvas em 47b88f486eb8 antes da incorporação. Especificadas a ordem da informação, a derivada no ramo de uma raiz interior única regular, a transferência e a duração do tratamento.
- Primeira incorporação. REVISE em f3408013039d. Corrigidos o escopo da comparação em base comum, a unicidade e a distinção entre participação e lucro. PASS sem ressalvas para b61d9836cd3a, PDF 4fd570c348cb. Esse parecer precede o teorema adicional.
- Código aprovado antes da execução por agentes independentes. Nota A de review-python para ia_duas_artigo.py d598bd094bca, ia_h_comum.py c00bba0d4d33 e ia_permanente.py 9bac3e045198. Nota A de review-r para figuras_ia_duas.R cc360a65a14b e render_ia_diffusion.R 8364f5450817. Executado o driver de ilustrações fixas, sem rodar nova busca. [Cálculos reproduzidos](../2026-12-18_ia_duas_contas.md). As duas figuras numéricas são novas e o diagrama de decisões está no Rmd.
- O cálculo usa distribuições uniformes, respostas interiores e raízes forçadas únicas nas ilustrações. O isolamento polinomial por Descartes usa coeficientes racionais e bisseção. A grade serve apenas ao desenho. Os parâmetros ilustrativos foram escolhidos após exploração anterior e não estimam prevalência. Mantida a Tabela 3 descritiva. Os arquivos nos dois manifestos de dados foram conferidos por SHA-256, sem nova coleta ou reestimação.
- A revisão independente nova com devils-advocate deu PASS sem ressalvas à prova de todos os pares, fonte 5d5533efb9ff. Verificou a transformação pelo complemento do risco, o mínimo quando a resposta satura, os extremos de frequência, os intervalos de adoção distintos, a comparação entre continuações, o exemplo de insuficiência e a soma mundial. Na incorporação, REVISE em fe8cccbf1dea por falta do suporte unitário no resumo. Corrigidos o resumo e a referência em A.4 à parte de A.2 que admite $p$ geral sob unicidade. **PASS sem ressalvas** para o fonte dd17cb5df7e1 e o PDF 54b62e20c6c8. Parecer analítico, sem validação empírica das premissas.
- Inspeção visual independente aprovada nas 20 páginas, inclusive nas duas páginas modificadas após o último parecer. Comparação das demais 18 por igualdade de PNGs. Arquivo ZIP íntegro, inventário e os 44 hashes do manifesto conferidos. Em pasta limpa, o pacote reproduziu exatamente as contas em Markdown, os dois CSVs, o texto extraído e as 20 páginas renderizadas a 1320 pixels. O diff foi verificado em reverso sem aplicação.

### Reprodução e retomada

Na raiz do ZIP extraído, conferir o manifesto antes de gerar novamente os arquivos.

~~~sh
shasum -a 256 -c MANIFEST.sha256
sh model/reproduzir_ia_duas.sh
~~~

Requisitos e execução estão em [LEIA_IA_DUAS.md](../../model/LEIA_IA_DUAS.md). O script não refaz a estimação descritiva da Tabela 3. A reprodução desse exercício tem instruções próprias em data/difusao_ia/README.md.

SHA-256 finais

~~~
dd17cb5df7e174bf0a29b68a2db036f38db951e0553642e5c549e1367b130631  ia_diffusion.Rmd
54b62e20c6c8b9af2182fba1489704dd094c026acad9f451ed318cc3fd211801  output/pdf/ia_diffusion.pdf
b13a69e184f290e4010b217835308b8ea0c0bf4f96acccfd0787fe70d684608a  output/ia_diffusion_fontes.zip
7fbea56a3f36274889579505e5442eb99e93a6370fd1c26e1488a0d328d87004  quality_reports/plans/2026-12-18_ia_diffusion_duas_datas.diff
~~~

Não há pendência de implementação ou revisão neste pedido. Na retomada, ler o Estado do plano de 14/12, depois pp. 5–10 e A.2. Para discutir exemplos ver A.7 e o arquivo de contas. A decisão de manter duas datas e $h$ comum está tomada. A decisão editorial sobre a permanência da seção empírica é do autor.
