# Decisões sobre o Deep Review

A versão de 29 páginas coincide nas citações, tabelas, apêndices e locais relevantes. O parecer não fornece hash do arquivo carregado. Cada item foi reconferido no original arquivado.

Fonte output/ia_diffusion_98e9edd967b4/ia_diffusion.Rmd · 98e9edd967b45ade6e79834a0ab37381b7b071fc2fac3ef21b6dba4c7ac5b497

PDF d9ed92deb7d247564efc646e503d052c71936a7ff2bce8e91664c5e655093996

Parecer 13e73a52f9149eba464acc2d97bf511031bd3e839fd27d719c8a490efd982815

Contrato ia_diffusion:98e9edd967b4:round1 · a20c5e6d50411fe410c59f1f59269c67a2203908a658de2f1989be8b1879ac46

Preservar o modelo e suas provas. Corrigir escopo e interpretação, com as contagens que já constam do pacote.

| Item | Avaliação | Encaminhamento |
|---|---|---|
| DR01 | CONFIRMED | Sinalizar P3 junto da Figura 1 sem atribuir seu resultado a esse mercado. |
| DR02 | PARTIAL | Explicar a comparação com a densidade média e o alcance para um par e para a garantia. |
| DR03 | PARTIAL | Motivar preços predefinidos e qualificar a conclusão sobre lucros. Não resolver um jogo novo de preços. |
| DR04 | PARTIAL | Mostrar o teste por par e por regra, somando ganhos mundiais antes do custo único. Distinguir R dependente da base fechada. |
| DR05 | REFUTED | Preservar a distinção entre inferência condicionada e garantia. |
| DR06 | CONFIRMED | Condensar a conclusão e qualificar o exemplo de financiamento. |
| DR07 | CONFIRMED | Manter o experimento de oferta. Apresentar cobertura como exercício conceitual sem extrapolar para publicação mundial. |
| DR08 | CONFIRMED | Separar decisão observada e frequência sobre G, preservar o teste em base fixa. |
| DR09 | CONFIRMED | Substituir N por casos sobre N e indicar a classificação. |
| DR10 | PARTIAL | Incluir resultados RAND concisos, mantendo a ressalva sobre a incerteza. |
| DR11 | CONFIRMED | Manter R² fora da tabela. |
| DR12 | PARTIAL | Explicitar a limitação sem ajustar outra curva. |

## DR01 · A figura pode ser confundida com a regra que responde a vendas.

Parecer 3–4 · L41, 58–63, 298, 890

A legenda define a regra anterior, mas a distinção só volta mais tarde. A.7 cobre apenas a decisão na participação fechada.

Sinalizar P3 junto da Figura 1 sem atribuir seu resultado a esse mercado.

## DR02 · A condição de P1 falha sempre que a densidade de Z cresce.

Parecer 2 · L176–189, 237, 331–335, 615–619

Falta indicar como ler a condição em distribuições unimodais. A derivada de F(z)/z tem sinal de z f(z) − F(z), não da inclinação local da densidade. O crescimento estrito desde zero é suficiente para violar a condição num limiar positivo alcançado. A garantia de P2 independe dela.

Explicar a comparação com a densidade média e o alcance para um par e para a garantia.

## DR03 · Preços fixos limitam os resultados sobre dissuasão e lucros.

Parecer 4–5 · L129, 147–161, 195–201, 222

O texto fixa margens sem motivar o horizonte da aplicação. Um corte de margem não muda estritamente as decisões em todos os casos. A base também pode mudar. Mantidos n e B, reduzir m₂ eleva p e reduz D em sentido fraco. Isso pode baixar T. A margem total ponderada pelas vendas pode cair.

Motivar preços predefinidos e qualificar a conclusão sobre lucros. Não resolver um jogo novo de preços.

## DR04 · Lucro de hospedagem e renda de exclusividade podem mudar o pagamento.

Parecer 5 · L129, 216, 290, 323–339

Falta o teste ajustado. Auto-hospedagem não é necessariamente receita comercial. R já entra no custo. Se o ganho de outros provedores for H, mantendo a reserva do desenvolvedor, some H a vR_A. Contar cada lucro uma vez.

Mostrar o teste por par e por regra, somando ganhos mundiais antes do custo único. Distinguir R dependente da base fechada.

## DR05 · Tabela 2 implicaria que pagamento revela expansão em geral.

Parecer 2, 5 · L282–290, 661

A nota exige expansão em todos os pares pagantes e pelo menos um par pagante. O exemplo usa μ de 0,70. O filtro pode mudar, a lógica condicional permanece.

Preservar a distinção entre inferência condicionada e garantia.

## DR06 · Faltam as duas qualificações comerciais na conclusão.

Parecer 8 · L489–497

A síntese não lembra preços e lucros omitidos. Uma oração basta para delimitar a aplicação.

Condensar a conclusão e qualificar o exemplo de financiamento.

## DR07 · Cobertura parcial de assistência não reproduz a publicação universal.

Parecer 6–7 · L474–485, 839–841

O desenho de duas etapas aparece junto da comparação entre os dois extremos. A designação individual requer cobertura interior e a alternativa pública não é excludente.

Manter o experimento de oferta. Apresentar cobertura como exercício conceitual sem extrapolar para publicação mundial.

## DR08 · Uma eleição comum impede recuperar frequências ex ante de um só corte transversal.

Parecer 7 · L323, 331, 483–485

A redação sugere decisões independentes apesar do choque comum. Variação entre mercados condiciona no choque realizado.

Separar decisão observada e frequência sobre G, preservar o teste em base fixa.

## DR09 · Faltam frequências dos desfechos e definição de continente na tabela.

Parecer 7 · L451–466

Só há N e menção a continente. Existem seis pares de contagens, com Américas reunidas. Conferência de data/difusao_ia/processed/modelos.csv, docs/DATA_DICTIONARY.md e analise.R.

Substituir N por casos sobre N e indicar a classificação.

## DR10 · Faltam protocolo de leitura, sensibilidade e tratamento da imprecisão.

Parecer 3, 7 · L462–468

O texto omite o corte superior e a sensibilidade à leitura. O pacote já documenta a codificação e calcula ambos. O artigo já descreve a perda de precisão e os intervalos da Microsoft. As linhas alto e sem_ajustes distinguem a definição do desfecho e a seleção de países. Conferência de data/difusao_ia/processed/modelos.csv, docs/DATA_DICTIONARY.md e analise.R.

Incluir resultados RAND concisos, mantendo a ressalva sobre a incerteza.

## DR11 · A tabela omite R².

Parecer 7 · L449–462

A estatística não consta. R² não testa limites das probabilidades nem separa seguro e substituição. As taxas de base têm prioridade para interpretar os pontos percentuais. Conferência de data/difusao_ia/processed/modelos.csv, docs/DATA_DICTIONARY.md e analise.R.

Manter R² fora da tabela.

## DR12 · Uma reta ignora a não monotonicidade prevista.

Parecer 7–8 · L66–88, 325, 443–468

Uma inclinação pode esconder efeitos opostos. A inversão de sinal é possível, sem formato universal. A distância não mensura μ. A regressão é descritiva. Adicionar um polinômio não identifica a previsão. Conferência de data/difusao_ia/processed/modelos.csv, docs/DATA_DICTIONARY.md e analise.R.

Explicitar a limitação sem ajustar outra curva.

## Resultado

6 confirmados, 5 parciais, 1 refutado. Nenhum item sem resolução ou reservado ao autor. Novos jogos de preço e extrapolação de coberturas intermediárias não se justificam nesta revisão.

READY_FOR_IMPLEMENTATION
