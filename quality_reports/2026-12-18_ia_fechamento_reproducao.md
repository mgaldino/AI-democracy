# Reprodução do relatório sobre coerção tecnológica

Data de referência de 18 de dezembro de 2026. Exercício teórico com números sintéticos. A especificação e as quatro tabelas vêm de [ia_modelo_minimo.tex](../model/ia_modelo_minimo.tex). O arquivo é referência histórica. A figura externa dessa nota não é necessária para compilar o relatório novo. A justificativa de Z e os planos acompanham o pacote para documentar a interpretação e as decisões. Links históricos para outros arquivos do projeto podem apontar para fora do ZIP.

## Ambiente e comandos

Executar da raiz do projeto ou do ZIP extraído. Python 3.10 ou posterior, biblioteca padrão. Usados Python 3.15.0, pdfTeX 1.40.28, LaTeX com babel brasileiro, mathpazo, helvet, amsmath, amssymb, geometry, booktabs, tabularx, graphicx, xcolor, fancyhdr e hyperref. Poppler para extração e renderização. O empacotamento usa shasum, zip, unzip, cmp e mktemp.

```sh
shasum -a 256 -c quality_reports/2026-12-18_ia_fechamento_sha256.txt
python3 -B model/verificar_ia_faixas.py
shasum -a 256 -c quality_reports/2026-12-18_ia_fechamento_sha256.txt
sh model/compilar_ia_fechamento.sh
```

O segundo script Python importa e executa o primeiro. Para gerar apenas as contas principais use `python3 -B model/verificar_ia_fechamento.py`. O verificador reconstrói as quatro tabelas comparando dez linhas de níveis e seis de diferenças com [as contas originais](2026-12-16_ia_minimo_contas.md). A variação da tabela 1 tem controle adicional. As frações são exatas nas operações. A bisseção usa a inversão da prova 11 e verifica sinais nas pontas, com intervalo final menor que 10⁻²⁷ ou zero exato. A formatação final usa ponto flutuante. A prova analítica estabelece completude, inclusive nas fronteiras. O programa reproduz as contas de ambos os acessos, compara duas formas de calcular U e testa extremos do suporte, empates, contraexemplo e ganhos nas duas faixas. Nenhuma divergência com as tabelas originais nos arredondamentos publicados.

A compilação importa os arquivos de provas e balanço no fonte principal, gera [o PDF](../output/pdf/ia_fechamento_analitico.pdf) em duas passagens e renderiza as páginas em tmp/pdfs/ia_fechamento. O carimbo PDF tem tempo fixo em UTC. IDs internos do PDF podem variar com o diretório. Para recriar o pacote e testar uma extração nova rode `sh model/empacotar_ia_fechamento.sh` após os comandos acima. A verificação compara hashes de fontes e resultados, texto extraído e cada PNG a 1200 pixels no lado maior com a compilação da raiz. Não depende de rede nem de Lean.

## Verificação matemática e visual

Consultar o [parecer](2026-12-18_ia_fechamento_parecer.md), as [respostas](2026-12-18_ia_fechamento_respostas.md), a [revisão dos scripts](2026-12-18_ia_fechamento_python.md), as [contas](2026-12-18_ia_fechamento_contas.md) e os [empates](2026-12-18_ia_fechamento_faixas.md). As fontes finais têm os hashes indicados na resposta. Inspeção visual delegada das 16 páginas renderizadas, incluindo a reconferência da tabela 9 ajustada. O PDF no projeto tem SHA-256 `b8096f685c687a00378db66d2d591b637e871150912ca2cc2673b9947ba511d2`.

A recompilação em diretório independente reproduziu o próprio SHA-256 do PDF, o texto e todos os 16 PNG. Os hashes dos resultados Markdown também permaneceram idênticos. O programa de empacotamento compara os artefatos renderizados e imprime os dois hashes de PDF para conferência. O manifesto registra os 19 arquivos usados no pacote, excluído o próprio manifesto.
