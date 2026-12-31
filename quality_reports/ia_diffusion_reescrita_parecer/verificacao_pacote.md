# Verificação do pacote de replicação

Gerado por `sh quality_reports/ia_diffusion_reescrita_parecer/empacotar.sh`, na raiz do repositório, depois de `sh model/reproduzir_ia_duas.sh`.

- 47 arquivos do manifesto conferidos, inclusive 29 da pasta de dados, iguais aos do pacote da tag ia-diffusion-v2.1. A regressão do Apêndice A.8 não foi reestimada.
- `model/ia_conjuntos_provas.md` regenerado como extrato literal de A.1 a A.6.
- O pacote foi extraído em pasta isolada, sem as figuras e os relatórios distribuídos, e o pipeline rodou inteiro. Três CSVs e dois relatórios foram reproduzidos byte a byte.
- Texto e imagens das 37 páginas do PDF reproduzidos, com a comparação de imagens a 900 pixels no lado maior. Datas e metadados internos do PDF não entram na comparação.
