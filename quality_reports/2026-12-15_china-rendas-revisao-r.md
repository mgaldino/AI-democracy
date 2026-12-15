# Revisão independente do código de renda nacional e fechamento

## Resumo executivo

Versão com duas janelas aprovada para executar em 15/12/2026. Revisão estática com a skill `review-r`. Não executei nem alterei o [script](../model/verificar_china_rendas.R). SHA-256 aprovado `2cf14fb3c763f1e968acadf27d513a96ecda784c411a7a32c30c75029bc1da41`. O parecer cobre as configurações especificadas e o jogo em que cada programa garante adesão em cada contingência e o governo reotimiza o pagamento no perfil realizado.

## Revisão do exercício encadeado

Nas linhas 40–58 as capacidades e a cópia corrente determinam as receitas locais. O implementador corrigiu a chamada incompleta na linha 58 antes da execução. As três chamadas agora recebem as receitas do perfil atual. Nas linhas 140–164 a primeira janela começa sem cópia e a seguinte conserva a geração publicada, de capacidade nove. A inversão da ordem de capacidades, caixas e parâmetros fiscais mantém os recursos de cada país. As asserções de liderança e dos perfis FO e FF são coerentes com os incentivos. A tabela 3 restaura a ordem China, EUA dos resultados, mantendo as ações em ordem de liderança. Trata-se de duas decisões separadas com estado herdado, sem compromisso ou antecipação entre janelas.

As referências de linhas abaixo são da versão anterior aprovada, SHA-256 `bf7bad2a98cbbffb794a90402c89b447e51a447d4db2cebb2360edcc391278a4`. A partir da antiga linha 42 somam-se sete linhas na versão encadeada.

## Nota geral A

## Problemas críticos

A aprovação anterior, referente ao hash `cc85881947937689029f5814900b0debcf6067878ccde1af5c7ca5baac3c211a`, foi superada. O executor relatou falha na restrição de que a líder sempre prefere FO a OO. Eu havia endossado indevidamente essa restrição e a indiferença universal da seguidora entre OF e OO. A primeira revisão considerou apenas a receita realizada pela rival e ignorou o efeito da ação sobre a receita em caso de recusa. As linhas 70–80 da versão corrigida incorporam essa resposta do piso. Não identifiquei outro impedimento para executar os exercícios especificados.

## Melhorias importantes

A rotina seleciona equilíbrios puros com retenção em empate contra ação pura. Se nenhum for selecionado, as linhas 92–98 atendem a ciclos de respostas estritas com ganhos de sinais opostos para cada governo. Isso não enumera misturas coexistentes com soluções puras nem resolve ciclos degenerados com indiferença exata. Por exemplo, se A for negativo, B e A2 positivos e B2 nulo, não há perfil puro que sobreviva à convenção de retenção e a mistura interior exigida pelo código também não existe. O código interrompe nesse caso. Não vejo tal configuração nos exercícios da grade ou nas buscas de raízes definidas aqui. Se outros parâmetros forem acrescentados, tratar esse caso à parte.

## Sugestões

- O teste da mistura verifica a fórmula quando o ramo é alcançado. Não apresentar esse ramo como testado por simulação sem exemplo em que ele tenha sido acionado.
- Os parâmetros atuais mantêm os treinos no ramo logarítmico ou em sua borda, pois o caixa independente é pelo menos um. Rever o piso tecnológico se houver caixa menor ou hardware desigual.
- A ordem dos vetores é líder e seguidora. O último caso mantém os atributos nacionais do segundo e troca a posição de cada país.

## Pontos positivos

- Linhas 9–19. As receitas sob retenção, monopólio residual e publicação da melhor geração coincidem com a solução da demanda.
- Linhas 20–39. A raiz da condição de primeira ordem é truncada pelo teto e pelo piso. O piso pode exceder o espaço de investimento. Acima de ambos, só aumenta o custo. A grade acompanha esse domínio. Parâmetro fiscal zero desativa o instrumento.
- Linhas 40–69. A receita de recusa mantém a ação efetiva do outro país. Sem benefício complementar, o piso repõe a perda de caixa. A capacidade incorpora imediatamente a melhor publicação. A remuneração nacional considera receita e investimento e desconta o custo fiscal uma vez. A desigualdade da linha 68 é válida porque descontar a receita perdida do subsídio de abertura permite o mesmo investimento sob retenção, com queda de custo fiscal ao menos igual ao piso ao quadrado dividido pelo dobro do parâmetro fiscal.
- Linhas 70–80. Em FO a seguidora precisa receber pelo menos um para cobrir sua renúncia. Em OO essa exigência cai a zero. Se o piso era vinculante, a liderança pode reduzir o investimento da rival ao abrir mesmo com receitas da seguidora sempre nulas nesses dois perfis. A2 deduz a perda de vantagem, a licença monopolista e o custo próprio líquido, acrescentando o ganho de reduzir esse investimento. Comparando OF com OO, o piso da líder cai de oito para 6,125. A receita e o piso da seguidora permanecem nulos e seu ganho B2 é o logaritmo da razão dos investimentos da líder multiplicado por beta, fracamente positivo. Não se presume sinal de A2 ou igualdade de B2 a zero.
- Linhas 81–122. A enumeração compara unilateralmente cada perfil com a ação alternativa. Para ciclos estritos, a probabilidade de abertura da líder torna a seguidora indiferente e vice-versa, na ordem indicada. A primeira configuração é unilateral. Na segunda, a seguidora sob abertura contra retenção precisa pagar pelo menos cinco de custo fiscal e o treino da líder continua no teto, dando B negativo ao longo da busca. Assim FF ou OF permanece disponível ao buscar a raiz de A. Na terceira e quarta configurações o piso de um não limita a transferência ótima à seguidora sob FO, logo A2 é negativo. Na quinta o piso da líder ao abrir custa mais que todo o ganho tecnológico possível, de modo que ela retém contra ambas as ações. As condições de mudança de sinal e a raiz analítica unilateral permanecem consistentes.
- Exercício determinístico em R base, sem semente ou dados externos. As grades fiscais são vetorizadas e a saída é gravada depois das asserções. A inspeção não substitui o registro de execução dos testes.
