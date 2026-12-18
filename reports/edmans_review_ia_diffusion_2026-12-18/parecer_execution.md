# Parecer de Execution (Framework Edmans)

## Score de execução — 8,0/10

## Tipo de paper — Teórico, com ilustração empírica descritiva

**Manuscrito avaliado.** Manoel Galdino, *AI Diffusion under the Threat of Economic Coercion*, 18 de dezembro de 2026. Conferi o SHA-256 de `ia_diffusion.Rmd` e li integralmente as linhas 1–344 e o texto das dez páginas de `output/pdf/ia_diffusion.pdf`, incluindo as referências e o Apêndice A.1–A.6 nas páginas 8–10.

- SHA-256 do Rmd conferido e idêntico ao solicitado — `1ec1213c2f4552c295851a0d9b2b5a724311b70f1696eddad4eb9a32a6fae085`.
- SHA-256 do PDF — `be679cccfd9a247805d6b8e17a856191b66a537c0a9e1a1d71cde0f1cbcd7d6e`.

O parecer aplica a rubrica de execução para teoria, sem presumir um periódico específico. Conferi a lógica das provas e as relações algébricas por leitura e substituição. Não executei código de análise, nem reproduzi regressões, nem consultei materiais externos ao manuscrito e à rubrica.

## Resumo da estratégia

O artigo demonstra que a China pode financiar a abertura dos pesos, reduzir as concessões que Washington obtém e ampliar o mercado americano para uma tarefa já realizada com IA. A indução retroativa determina o risco de suspensão, as firmas antecipam esse risco ao escolher o fornecedor e a comparação entre as duas políticas determina a disposição de Pequim a pagar e a preferência de Washington. A questão decisiva para a execução é separar o quanto as firmas ganham por sofrer menos se houver suspensão do quanto ganham porque Washington muda de conduta.

## Princípio “Dados vs. evidência”

A Tabela 1 fornece uma demonstração construtiva de possibilidade. Nas duas últimas linhas, o incentivo chinês à abertura e a expansão americana coexistem. A mudança na avaliação americana do alinhamento inverte a preferência de Washington sem alterar os contratos ou as concessões. O Apêndice A.5 estabelece persistência local nas distribuições consideradas. A primeira linha mostra um contrafactual de política, pois Pequim não financiaria a abertura nesse cenário.

A Tabela 2 sustenta uma descrição condicional dos países observados. A associação mais precisa envolve a categoria de ganho de tráfego dos provedores chineses. A participação do DeepSeek em nível é outro desfecho. Nem o tráfego nem a distância diplomática revelam se a mesma firma tinha uma alternativa funcional para a mesma tarefa. O texto reconhece essas limitações, a data posterior da lista de países atendidos e a sensibilidade da precisão à exclusão de Rússia e Belarus. A evidência disponível deixa em aberto tanto o mecanismo de seguro quanto a motivação do governo chinês no mundo observado. Isso é compatível com a finalidade declarada da seção.

## Avaliação por dimensão

### T.1 — Distância entre premissas e conclusões · 8,0/10

Há conteúdo de equilíbrio na coexistência dos ganhos. A competição pode custar clientes ao fornecedor americano, Pequim pode julgar o ganho diplomático insuficiente para financiar a abertura e Washington pode preferir preservar a opção de condicionar o acesso. A.1 distingue a exigência de certificação da aplicação de uma suspensão. A.2 obtém a comparação de participações para qualquer par de raízes. A.4 contabiliza a perda de vendas uma só vez e distingue a preferência americana da decisão chinesa.

**E1 — Qual parte do resultado depende da mudança de conduta de Washington? Prioridade alta.** Introdução, linhas 29–33, Tabela 1, linhas 41–64, e proposição e A.3–A.5, linhas 131–163 e 282–334, pp. 1–2, 4–5 e 9–10.

As restrições sobre o suporte eleitoral garantem, para toda previsão admissível, que haverá exigência sob pesos fechados e nenhuma sob pesos abertos. O limiar de exigência é derivado da decisão ótima de Washington. Uma vez impostas as duas desigualdades, a eliminação da exigência já decorre delas. Ainda resta demonstrar a expansão comercial e verificar que os dois governos podem preferir a abertura. A prova faz isso corretamente. A leitura da introdução, contudo, pode sugerir que a desistência de Washington é decisiva para inverter a escolha comercial ilustrada.

A própria segunda linha permite separar os canais. Somando e subtraindo \(\ell_O q_F\) na identidade de A.2, obtém-se

\[
\Delta n =
\underbrace{(\ell_F-\ell_O)q_F-(b_F-b_O)}_{\text{efeito líquido a risco constante}}
+\underbrace{\ell_O(q_F-q_O)}_{\text{mudança no risco de suspensão}}.
\]

Mantendo o risco inicial de 0,456, o primeiro termo vale \((0,50-0,25)0,456-0,068=0,046\). O segundo vale \(0,25(0,456-0)=0,114\). Assim, dos 16 pontos percentuais de expansão, 4,6 já aparecem no exercício a risco constante e 11,4 provêm da queda do risco nessa ordem de comparação. Trata-se de uma decomposição contábil com referência em \(q_F\). Fixar \(q\) artificialmente não constitui uma terceira solução do jogo. Fora dessa região, a variação de \(q\) pode envolver também a resposta do parceiro e a decisão de aplicar a suspensão.

**Recomendação.** Apresentar essa decomposição e dizer se a tese exige que a reação política seja decisiva para o sinal. Se for esse o objetivo, basta indicar, dentro da região da proposição, a condição adicional \((\ell_F-\ell_O)q_F\le b_F-b_O<\ell_Fq_F\) para que a participação só aumente ao incorporar a queda do risco, tomando \(q_F\) como referência. A tese atual de possibilidade conjunta independe dessa condição mais forte.

### T.2 — Parcimônia · 8,5/10

O modelo usa o mesmo conjunto de decisões para estudar a possibilidade de coerção, o financiamento do rival e o ganho comercial da potência dominante. A heterogeneidade dos compradores produz demanda agregada transparente. A incerteza sobre o custo político de conceder uma exceção preserva a discricionariedade de Washington no último estágio. As hipóteses de distribuição simplificam a prova e a multiplicidade recebe tratamento separado. Não vejo razão para introduzir um mecanismo de seleção de equilíbrio.

**E2 — Relação entre o valor da cópia antes e depois da contratação. Prioridade média.** Abertura, linhas 25–31, preferências, linhas 70–74, e parametrização, linha 143, pp. 1, 3 e 4.

O ganho de atratividade da alternativa chinesa na compra inicial, \(b_F-b_O\), e o valor que a cópia preserva após a suspensão, \(\ell_F-\ell_O\), são duas primitivas separadas. No exemplo, valem 0,068 e 0,25. O leitor precisa entender por que a mesma tecnologia pode ter esses valores distintos para a mesma tarefa, sobretudo porque já existe um serviço chinês hospedado. A interpretação afeta diretamente a comparação em E1. Se a cópia fosse igualmente valiosa nas duas margens, o ganho líquido a risco constante seria \(-(1-q_F)(b_F-b_O)\le0\).

**Recomendação.** Explicar qual custo ou restrição difere entre escolher a plataforma no início e restaurar a operação após uma interrupção. Por exemplo, uma migração de emergência para outro serviço hospedado pode ser mais custosa do que escolher esse serviço de saída. Identificar isso como interpretação das primitivas e explicitar que a cópia funcional está disponível aos compradores americanos no regime aberto. A hipótese de igualdade de valores pode servir como referência analítica em uma frase, sem acrescentar outra etapa de investimento.

### T.3 — Caminho causal · 8,0/10

As escolhas essenciais estão livres no jogo. O parceiro escolhe o alinhamento, Washington avalia a exigência e depois a exceção, os compradores escolhem o fornecedor antes da eleição e Pequim compara a concessão evitada com o custo de abrir. A condição de existência em A.2 é explícita. A monotonicidade em A.3 garante unicidade no caso estudado. A.5 distingue conquista de clientes de lucro e A.6 enumera as continuações da ilustração com multiplicidade sem lhes atribuir probabilidades. Não identifiquei erro de prova que invalide o resultado central.

**E3 — A assistência individual e a abertura do mercado têm efeitos distintos. Prioridade alta.** Equilíbrio e investimento, linhas 103–127, e desenho sugerido, linhas 198–202, pp. 3–4 e 6.

O artigo corretamente limita a identificação experimental ao efeito da assistência antecipada e reconhece a possibilidade de aprendizado transferível. Há ainda uma diferença de unidade de intervenção. Se tratadas e controles estão expostas à mesma decisão política no mesmo mercado, compartilham o risco de suspensão. Atribuir a uma firma de massa desprezível uma cópia funcional não muda por si só a decisão de Washington. Se a assistência reproduzir as duas diferenças privadas entre regimes, sob risco comum \(q\) o contraste esperado de compras será \((\ell_F-\ell_O)q-(b_F-b_O)\). Se a ampla disponibilidade de cópias já dissuadir Washington, \(q=0\) para ambos os grupos e o contraste será fracamente negativo, mesmo quando o efeito da abertura do mercado inteiro é positivo. Um resultado individual negativo seria compatível com o mecanismo central.

**Recomendação.** Indicar expressamente o que o contraste individual mede a risco comum e por que controles podem se beneficiar da mudança política. Para testar a dissuasão, seria necessária variação na cobertura entre unidades sujeitas a decisões políticas distintas, além de informação sobre as exigências e as concessões. Basta esclarecer a interpretação do experimento proposto. A execução de uma nova coleta não é condição para o resultado teórico.

**E4 — Reconstrução das amostras descritivas. Prioridade baixa.** Texto introdutório da Tabela 2, tabela e nota, linhas 171–194, pp. 5–6.

O artigo informa 114 e 145 classificações recuperadas, seguidas de amostras de 109 e 136 países. Explicita a exclusão dos EUA e da China e identifica países retirados na última linha. Falta uma contagem que permita reconciliar as classificações recuperadas com a primeira linha, inclusive se EUA e China já estavam ausentes de algum mapa. A padronização da distância nos 105 países comuns está clara. Os intervalos HC3 explicitamente deixam de fora a incerteza na leitura cartográfica.

**Recomendação.** Registrar para cada mapa, em nota curta ou apêndice de dados, as exclusões por etapa e o critério de leitura dos casos ambíguos. Isso permite auditar o denominador sem atribuir ao exercício uma pretensão causal.

## Veredicto geral sobre execução

A execução sustenta o argumento de possibilidade conjunta em um mercado bilateral com adoção única em cada regime. As provas distinguem condições suficientes para a mudança política, uma equivalência comercial dentro dessa região e exemplos de preferências governamentais. A revisão de maior retorno é conectar a decomposição do ganho comercial ao desenho sugerido para estudá-lo. Ela permite entender como uma proteção que favorece o fornecedor americano no agregado pode reduzir as compras entre as firmas diretamente assistidas em comparação com as demais.

## Sugestões construtivas e índice único de críticas verificáveis

| ID | Prioridade | Síntese e ação recomendada |
|---|---|---|
| E1 | Alta | A Tabela 1 admite expansão a risco constante. Separar esse ganho do efeito da queda do risco e delimitar quando esta é decisiva. |
| E2 | Média | As vantagens da cópia na escolha inicial e após uma interrupção são primitivas distintas. Explicar por que podem divergir para a mesma tarefa. |
| E3 | Alta | O tratamento individual pode compartilhar o benefício político com os controles. Delimitar o contraste privado e o efeito da cobertura do mercado. |
| E4 | Baixa | As classificações recuperadas e as amostras elegíveis têm contagens diferentes. Documentar a passagem entre denominadores por mapa. |
