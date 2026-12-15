# Revisão do script de verificação da tecnologia Box–Cox

15/12/2026. Registro da revisão estática independente com a skill `review-r` antes da execução, seguido do registro da execução. O agente que programou não participou da revisão. [Script](../model/verificar_china_m1_m4_boxcox.R) com SHA-256 `056ec07a5c4674c0075c2048e9dd0189a4dc70dbae78dc6c929cf1268511a476`.

## Parecer do revisor em síntese

**Nota A para a grade declarada.** Nenhum problema crítico. O revisor conferiu a transformação Box–Cox por expm1, a derivada da utilidade pública, a busca da raiz e sua projeção nos limites de participação e saturação. A busca direta testa também os extremos. Os resultados comerciais e os limiares do custo político foram conferidos separadamente à mão. A análise é determinística e usa R base.

**Limites do código.** A inversão da participação usa a parte linear do valor privado nos contratos testados. Não extrapolar a outros tetos ou a pisos acima da saturação sem resolver por trechos. A grade tem acordos, venda lucrativa e computação positiva. Não inclui os casos de corte, ausência de venda ou investimento nulo. A variante com tipos privados na seção 6 de M4 e a derivada geral em relação à incidência foram examinadas analiticamente. As nove tabelas não estimam parâmetros.

## Execução após a revisão

O primeiro processo usou a configuração regional C por indisponibilidade da configuração padrão e escapou alguns caracteres na saída. A repetição com a configuração UTF-8 disponível no sistema corrigiu a apresentação. Para reproduzir da raiz em macOS com essa configuração instalada, execute

```sh
LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m1_m4_boxcox.R
```

Em R 4.6.1, duas execuções com essa configuração geraram o mesmo [relatório](2026-12-15_china-m1-m4-resultados.md), SHA-256 `e174dd6364fea90a27dfebb624359d8f39ee69bbc149fc1e662bb3d8fa0a1b58`. Passaram 74 contratos condicionais, correspondentes a duas políticas em 36 cenários mais o par da segunda oferta. O desvio máximo no valor entre a solução por condição de primeira ordem e a otimização escalar foi de 1,776 × 10⁻¹⁵. Esses testes verificam implementações do modelo em dados sintéticos. Não validam empiricamente as hipóteses.
