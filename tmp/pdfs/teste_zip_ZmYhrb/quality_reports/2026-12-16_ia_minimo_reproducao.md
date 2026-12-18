# Modelo mínimo de abertura, confiança e coerção

Nota de 16/12/2026, atualizada em 18/12/2026. O [PDF](../output/pdf/ia_modelo_minimo.pdf) apresenta seis páginas de resultados teóricos e exemplos sintéticos. O pacote de fontes reproduz a nota a partir da raiz do diretório extraído.

## Especificação

Pequim decide se financia a publicação. Com pesos abertos, o parceiro dispõe de uma alternativa local. Washington só decide sobre o fornecimento americano. As preferências são comparadas antes da eleição, por diferenças entre pesos abertos e fechados. O custo de uma exceção é o desgaste político doméstico de recuar após uma divergência observável.

A margem americana é 1 e o coeficiente de custo do alinhamento é 0,50. O desgaste político é uniforme entre zero e um. O choque eleitoral é uniforme entre −0,05 e 0,05. A vantagem comercial e a perda em crise são 0,628 e 0,50 em F, 0,56 e 0,25 em O. As médias bilaterais são 0,35, 1,20, 1,50 e 1,80. A China atribui valor 0,60 à redução unitária do alinhamento. Renda de exclusividade de 0,10 e custo fiscal marginal de 0,20 implicam custo de publicação de 0,12.

## Reprodução

Use Python 3.10 ou superior com ReportLab 4, pdfLaTeX com português brasileiro, Palatino e Helvetica, e Poppler. Ambiente verificado com Python 3.12.14, ReportLab 4.4.9 e pdfTeX 1.40.28. Se houver vários interpretadores, selecione o que contém ReportLab.

```sh
python3 model/verificar_ia_minimo.py
sh model/compilar_ia_minimo.sh
```

O primeiro comando gera a [tabela de conferência](2026-12-16_ia_minimo_contas.md) e a [figura vetorial](../output/pdf/ia_minimo_confianca.pdf). As asserções devem estar ativas. O segundo recompila a nota em duas passagens e rasteriza as seis páginas em `tmp/pdfs/ia_minimo/`. É possível recompilar só o documento com a figura incluída. O carimbo de criação do PDF varia.

## Conferência

A revisão independente com a skill `review-python` aprovou o script antes da execução. SHA-256 revisado e executado `193e78ac46673e1539aa32ea8d4dc863450b6d9e062ca9b5111ad6057687183d`.

O script confere os resíduos de adoção e compara o valor americano da opção de condicionar com a soma do lucro esperado e do ganho diplomático menos o custo político esperado das exceções. A busca por mudança de sinal e bisseção pode perder tangências. A prova por trechos da página 4 estabelece a contagem das raízes do exemplo.

As seis comparações das tabelas 3 e 4 passaram nas verificações de ganho chinês, ganho americano e lucro das empresas americanas. As raízes e a figura da versão anterior foram preservadas. Houve revisão analítica independente e inspeção visual das seis páginas. Cada par de equilíbrios de adoção fixa uma continuação por estado de acesso, inclusive a mesma para retenção e recusa. A tabela 4 mostra as alternativas sem selecionar uma delas. O exercício não constitui calibração empírica nem verificação em Lean.
