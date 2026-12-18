# Difusão da IA e distância diplomática dos EUA

*Análise exploratória de dados por país, 18 de dezembro de 2026*

**A associação aparece com mais clareza no ganho de tráfego dos modelos chineses.** A participação do DeepSeek, medida separadamente, mostra um padrão menos preciso. O contraste interessa porque a procura por alternativas pode crescer tanto pela expectativa de um corte futuro quanto por restrições já vigentes.

## O que os mapas permitem comparar

A [RAND](https://www.rand.org/pubs/research_reports/RRA4355-1.html) informa ter estudado 135 países usando a Similarweb. Recuperei 114 classificações de sua figura 2. O numerador da participação é o tráfego para sites de modelos chineses e o denominador é o tráfego local para os sites de modelos considerados. A cor representa a diferença depois e antes do lançamento do DeepSeek R1. A [Microsoft](https://www.microsoft.com/en-us/research/wp-content/uploads/2026/01/Microsoft-AI-Diffusion-Report-2025-H2.pdf) mostra a participação do próprio DeepSeek em 2025. Recuperei 145 classificações da p. 10. O mapa não detalha o denominador nem a janela exata. A coluna da Microsoft combina faixas e, quando disponíveis, rótulos explícitos.

Table: Mudança da participação chinesa no tráfego web e nível de participação do DeepSeek em cinco países.

| País | RAND, mudança em pontos percentuais | Microsoft, nível |
|:-----|:----------------------------------:|-----------------:|
| Rússia | 10 ou mais | 43% |
| Irã | Sem dado | 21–25% |
| Brasil | 5 a 10 | Até 5% |
| Chile | 0 a 5 | Até 5% |
| Alemanha | 0 a 5 | Até 5% |

Entre países com os controles disponíveis e excluindo EUA e China, **7 de 9** membros do [BRICS](https://brics.br/en/about-the-brics) ficaram acima da primeira faixa da RAND, contra **5 de 34** da [OCDE](https://www.oecd.org/en/about/members-partners.html). Na Microsoft foram 6 de 10 e 10 de 33, respectivamente. O contraste pode refletir renda e geografia. Os demais países registraram 41 de 66 e 68 de 93. Na Microsoft, a frequência entre esses demais países supera a do próprio BRICS.

## Uma comparação com renda e geografia semelhantes

A variável política é a distância absoluta entre o país e os EUA nos [pontos ideais da Assembleia Geral da ONU](https://doi.org/10.7910/DVN/LEJUQZ) em votações finais de 2023. Um desvio-padrão equivale a 0,7334 unidade nos 105 países comuns. Uso regressões lineares com o mesmo peso para cada país. O desfecho vale 100 para as cores acima da primeira faixa e zero para a primeira. Na RAND isso significa ganho moderado ou grande. Na Microsoft significa participação acima de 5%.

Table: Diferença estimada na probabilidade de superar a primeira faixa, em pontos percentuais por desvio-padrão de distância. IC de 95% entre colchetes.

| Ajuste e amostra | RAND | N | Microsoft | N |
|:---------------------|------------------------:|----:|------------------------:|----:|
| Sem ajuste | 25,1 [18,2 a 32,0] | 109 | 15,6 [6,9 a 24,2] | 136 |
| Renda | 24,2 [13,2 a 35,2] | 109 | −3,4 [−14,4 a 7,5] | 136 |
| Renda e continente | 23,1 [7,9 a 38,3] | 109 | 8,2 [−5,6 a 21,9] | 136 |
| Com acesso listado | 17,7 [−0,4 a 35,8] | 107 | 4,4 [−12,8 a 21,7] | 133 |
| Países comuns | 23,2 [7,1 a 39,4] | 105 | 6,0 [−14,3 a 26,3] | 105 |

\newpage

As duas últimas linhas incluem o log do [PIB per capita de 2023](https://data.worldbank.org/indicator/NY.GDP.PCAP.CD) e efeitos fixos de continente. Os intervalos usam erros-padrão HC3 e a distribuição t. A incerteza sobre leitura de mapas, escolha de países e correlação entre vizinhos fica fora desses intervalos. As estimativas se referem à probabilidade de um país estar em faixas superiores. Não representam o quanto cresceu o tráfego.

## O que muda com as exclusões

A amostra com acesso listado retira Rússia e Belarus da RAND e também Irã da Microsoft. A [lista da OpenAI](https://help.openai.com/en/articles/7947663-chatgpt-and-openai-api-supported-countries-and-territories) foi consultada em dezembro de 2026. Ela não comprova acesso em 2025 e cobre apenas um fornecedor. Essa verificação reduz a estimativa e a precisão nas duas fontes.

Na RAND, ao excluir todos os países com alguma intervenção manual em qualquer mapa, a estimativa é 19,2 pontos [−3,3 a 41,7]. Sem a Europa, é 18,8 [−3,1 a 40,6]. Ao considerar apenas a faixa superior da RAND como ganho grande, é 18,0 [3,6 a 32,5]. Os resultados completos para ambas as fontes estão em `processed/resultados.md`.

## Limites dos dados recuperados

- **RAND.** Não localizei o painel original por país e mês. A nota da figura 2 compara março–dezembro de 2024 com janeiro–agosto de 2025. O texto descreve abril–dezembro e janeiro–maio. Uso as classes da figura sem resolver essa discrepância nem atribuir valores exatos às fronteiras. As 30 barras da figura 3 são aproximações separadas, selecionadas pela participação posterior. Para o Iêmen, por exemplo, a leitura da barra posterior dá 31,8% e a nota 20 cita 35,3%.
- **Microsoft.** O [CSV público](https://github.com/microsoft/ai-diffusion-report) cobre 147 economias, com estimativas de uso geral de IA generativa por pessoas em idade ativa desde o primeiro semestre de 2025 até o segundo trimestre de 2026. Essa série tem denominador próprio. Seria incorreto usá-la como a participação do DeepSeek.
- **Hipótese.** Os mapas não medem downloads de pesos por unidade de PIB. Renda per capita é um ajuste para diferenças de riqueza. A distância política pode captar afinidade com a China, sanções presentes ou políticas domésticas. Preço, idioma e distribuição também podem explicar os resultados. O modelo não atribui equilíbrios a países.

## O próximo teste

A primeira comparação útil seria medir downloads de pesos chineses por país de requisição e mês em relação ao PIB e ao número de desenvolvedores, separando nuvens e automação. Para distinguir seguro de substituição, seria preciso ligar a disponibilidade de uma cópia local operacional à decisão de contratar ou renovar o serviço americano para a **mesma tarefa**, com uma medida anterior do risco percebido. Um país pode comprar pouco da China e ainda assim se beneficiar da alternativa.

Os comandos de reprodução e as regras de extração estão em `docs/COLLECTION_LOG.md` e `docs/DATA_DICTIONARY.md`.
