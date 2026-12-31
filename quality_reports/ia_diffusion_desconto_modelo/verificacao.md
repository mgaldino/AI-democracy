# Reprodução local da versão com desconto

O comando sh quality_reports/ia_diffusion_desconto_modelo/verificar.sh passou. Executar após sh model/reproduzir_ia_duas.sh na raiz do projeto com a tag local ia-diffusion-v1.0. O verificador reconstrói o ZIP com os insumos empíricos da tag e testa o pacote em uma pasta vazia. Requer também Git, zip, unzip, shasum e Poppler.

- 45 arquivos conferidos pelo manifesto, dos quais 29 insumos da pasta de dados preservados da versão anterior.
- Extrato das provas A.1 a A.6 idêntico ao original da versão com desconto. Figura 2 e tabelas 2 e 4 idênticas à versão anterior no fonte. A estimação descritiva da Tabela 4 não foi repetida.
- Duas bases CSV das figuras e dois relatórios de cálculos reproduzidos byte a byte. Antes de executar, o teste retirou as figuras, os CSVs e os relatórios distribuídos da cópia temporária. O pacote regenerou essas saídas e compilou o artigo.
- Texto extraído com layout e imagens de todas as 30 páginas com lado maior de 900 pixels idênticos aos do PDF de trabalho. A comparação ignora datas e outros metadados internos do PDF.

A reprodução testa a consistência dos artefatos. A validade das demonstrações foi examinada em revisão independente.
