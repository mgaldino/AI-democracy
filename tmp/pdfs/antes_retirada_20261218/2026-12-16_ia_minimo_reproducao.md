# Modelo mínimo de abertura, confiança e coerção

Nota de discussão de 16/12/2026. Documento principal em `output/pdf/ia_modelo_minimo.pdf`. Os dados são sintéticos. O exemplo é novo e unifica os casos anteriores, sem alterar seus arquivos.

Em 18/12/2026, a [justificativa política de $Z$](../notes/ia_custo_politico_excecao.md) substituiu a explicação por disputa de agenda. O PDF foi recompilado e as seis páginas foram conferidas. As equações e os valores foram preservados, sem nova execução do Python.

## Reprodução

Na raiz do repositório ou do pacote extraído, use Python 3.10 ou superior com ReportLab 4, pdfLaTeX com português brasileiro, Palatino e Helvetica, e Poppler. A versão usada tem Python 3.12, ReportLab 4.4.9 e pdfTeX 1.40.28.

```sh
python3 model/verificar_ia_minimo.py
sh model/compilar_ia_minimo.sh
```

O primeiro comando recria a figura vetorial e a tabela das contas com as asserções ativas. Não usar a opção de otimização do Python. O segundo recompila a nota em duas passagens e rasteriza as páginas em `tmp/pdfs/ia_minimo/`. É possível recompilar só o documento com a figura incluída. O carimbo de criação do PDF varia.

## Escopo das verificações

O exemplo usa margem americana 1, coeficiente de custo do alinhamento 0,50, custo político de exceção uniforme entre zero e um e choque eleitoral uniforme entre −0,05 e 0,05. A vantagem comercial e a perda em crise valem 0,628 e 0,50 em F, 0,56 e 0,25 em O. Os valores das médias bilaterais são 0,35, 1,20, 1,50 e 1,80. O exercício de restrição usa benefício unitário chinês 0,60, renda sacrificada 0,10, custo fiscal marginal 0,20 e custo da restrição 0,003.

O revisor de Python aprovou o código antes da execução. O script compara o payoff americano calculado pelo valor da opção com a soma de lucro efetivo e ganho diplomático menos o custo político esperado das exceções. A busca por mudança de sinal e bisseção serve de conferência. O argumento de monotonicidade por trechos da nota estabelece a contagem das raízes do exemplo. As três decisões da tabela 3 têm testes separados.

Revisão analítica independente das quatro proposições e inspeção visual das seis páginas concluídas. A solução fixa uma continuação por estado de acesso em todas as histórias, inclusive na recusa da firma e no bloqueio. Os casos principais de sinais opostos entre países não exigem essa seleção. Não há calibração empírica, prova no Lean ou demonstração de que as instituições descritas operam assim nos EUA.
