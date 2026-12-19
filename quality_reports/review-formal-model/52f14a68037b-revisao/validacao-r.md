# Figura 3 e validação independente do código

O agente validar_figura aplicou review-r antes de cada execução. Registro consolidado pela coordenação. A escala dessa skill termina em A. O conceito editorial para D7 é atribuído em separado por outro leitor.

| Versão | Código R, SHA-256 | Parecer prévio | Figura produzida, SHA-256 |
|---|---|---|---|
| 1 | f629d6b86481f2c738eddd226e93e1055a00a8ef8685400cd012060497a93529 | A−, autorizada renderização. Distinguir o início do segmento e os marcadores de solução na legenda. | c39bcdd4cc990929c989babb2f17e0ac93e313e05d5dd2a93fe432c54bc9cda7 |
| 2 | 514d3f46bbd1b8180432e2123d07503ff1ff01c85d00905afaa7fcaa282474a1 | A, autorizada execução. Duas alterações de posição sem mudar o cálculo ou as referências. | 817b359a5596a92da4dbd0b7e13e962dc7dc6c93db65cb790aa3d555c68267b0 |

A conferência dos dados e da transformação afim do detalhe confirmou que o início do segmento esquerdo, em 20,01%, não é a solução a μ = 0,620. O gráfico amplia os mesmos pontos e a mesma linha do painel A. A curva cruza a referência em 22,01%. O painel B tem três soluções a μ = 0,700. A verificação visual da primeira versão em duas escalas motivou baixar a indicação do número de equilíbrios e encurtar o trecho ampliado após o cruzamento para afastá-lo do rótulo.

Os dois CSVs de entrada são os da versão 52f14a68037b. A interpolação no R serve ao posicionamento dos marcadores. O isolamento de raízes continua no [cálculo original](../../2026-12-18_ia_duas_contas.md). O código e os arquivos da análise empírica permaneceram intactos.

Na conferência final da figura isolada, o agente validou o hash da segunda versão e inspecionou renderizações de 615 e 1.500 pixels. As duas folgas foram resolvidas, sem cortes ou sobreposições. A diferença de 0,000123 continua pequena na escala do painel inteiro, razão para manter a ampliação no interior do painel A.
