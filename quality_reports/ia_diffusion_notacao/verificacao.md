# Verificação da revisão de notação

A execução de `sh quality_reports/ia_diffusion_notacao/verificar.sh` passou na raiz do repositório após a geração do artigo. A comparação usa a tag local ia-diffusion-v2.0 e requer Git, Ruby 2.7 ou posterior, zip, unzip, shasum e Poppler, além das dependências descritas no guia de reprodução.

## Invariância dos resultados

- Tabelas 1, 3 e 4 idênticas. Tabela 2 idêntica após a troca de índices e custo. Tabela 5 com as mesmas 20 entradas decimais, na mesma ordem de regimes.
- As 804 coordenadas da Figura 3 coincidem após recodificar F como C. O CSV da Figura 1 é idêntico. A cronologia permanece inalterada.
- Relatório de cálculos com 521 expressões numéricas idênticas linha a linha.
- Certificado de A.7 com 68 expressões numéricas idênticas linha a linha.

Os dois vetores de coeficientes racionais são idênticos byte a byte. O teste do certificado trata separadamente o fator 2 da identidade de M acrescentada à legenda. O teste preserva os sinais e as casas decimais das quantidades comparadas. A conferência matemática dos enunciados e provas foi feita separadamente.

## Reprodução do pacote

- 45 arquivos do manifesto conferidos, inclusive 29 insumos preservados da pasta de dados. Sem reestimação da Tabela 4.
- Extrato de A.1 a A.6 idêntico ao manuscrito. Os cálculos foram repetidos em pasta isolada sem as saídas distribuídas. Os dois CSVs e os dois relatórios foram reproduzidos byte a byte.
- Texto e imagens das 30 páginas do PDF reproduzidos, com a comparação de imagens a 900 pixels no lado maior. Datas e metadados internos do PDF não entram na comparação.
