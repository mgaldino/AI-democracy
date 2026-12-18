# Sensibilidade ao custo político de recuar e à incerteza eleitoral

## Estado

Manoel pediu distinguir o mecanismo das formas funcionais na variante de [experiência comum aos dois regimes de abertura](2026-12-18_equilibrio_h_comum.md). A [nota analítica de sete páginas](../../output/pdf/ia_distribuicoes.pdf) estende as [fronteiras anteriores](2026-12-18_fronteira_h_comum.md). O [manuscrito](../../ia_diffusion.Rmd) continua intacto. A integração ao artigo não foi decidida. Ver também o [estado do projeto](2026-12-14_preferencias-marginais-e-abertura.md#estado).

**Escopo mantido.** Duas datas, troca livre, escolha inicial com habilidades específicas de valor h igual nos dois regimes, heterogeneidade permanente uniforme. A abertura apenas melhora a competitividade chinesa, d = B_F − B_O > 0. Margens unitárias nas duas datas. O custo doméstico Z de recuar é independente do valor eleitoral β do alinhamento, que tem média μ. Após falha só a margem da segunda data está em risco. Adoção única em ambos os regimes nos resultados principais. As demais raízes são registradas sem seleção. O parceiro escolhe a = min(1,pL/c), c > 0. Não há restrição c ≥ h na variante. Os exemplos com risco muito baixo usam c < h. Para isolar cada variação, as Tabelas 2 e 3 mantêm constantes os demais parâmetros. As distribuições e os demais contraexemplos são escolhas analíticas para testar necessidade, sem pretensão de calibração ou estimativa de prevalência.

**Conclusões.** A expansão exige q_F > 2d/(h+d). Para obter ao menos y adicional, q_F ≥ 2(d+y)/(h+d+y). Se a densidade de β é limitada por m, Dq_F > A_F(2−q_F)(3−q_F)/(2m) com D = E[min(Z,n_F)] e A_F a probabilidade de alinhamento. O tamanho da queda de risco e a massa eleitoral entre os dois limiares são decisivos. Com d=0,06 e h=0,16, o piso comercial é aproximadamente 54,55%. Com d=0,07 e h=0,72 é 17,72%.

Com E Z = 0,50, eleição uniforme de meia largura e = 0,05 e financiamento bilateral C/v = 0,20, o ínfimo do risco inicial necessário à expansão fica entre (55−√3001)/2 ≈ 10,93% e 11,98336% (arredondado). A nota não determina o ínfimo exato. O caso de 11,98336% começa com 70,00488% das firmas, ganha só 0,00512 ponto percentual e Washington perde. Com outra mistura contínua de mesma média, a participação vai de 76,30% a 77% com risco inicial de 19,32% e ganho dos dois governos. Nos dois exemplos a exigência em F é certa. Assim, os limites de 60%, 12,80% e 23,67% da nota anterior não valem em geral. A primeira comparação mantém a média de Z, mas permite variar a variância. A Tabela 2 mostra inversão de sinal até com média, variância e suporte fixos via polinômio de Legendre. O formato eleitoral também afeta unicidade.

Maior dispersão eleitoral aumenta a adoção localmente se o governo médio exige e a margem é ativa, e a reduz se o médio se abstém. A diferença entre regimes pode mudar de sinal. No exemplo das Tabelas 2–3 a expansão desaparece em e=0,075, e há três raízes fechadas em e=0,015. Não extrapolar dos pontos testados para intervalos. Com uniformes e e, d e μ tendendo juntos a zero, há expansão com financiamento bilateral, ganho americano e risco arbitrariamente pequeno. A expansão também converge a zero. Reduzir só e com d/h fixo positivo não elimina a barreira comercial.

**Retomada.** Ler primeiro as pp. 1, 3 e 6 da nota, depois as comparações nas pp. 4–5 e a prova da p. 7. Se houver interesse do autor, o próximo passo conceitual é escolher qual magnitude de ganho explicar e só então avaliar a incorporação dos resultados gerais. Não tratar as misturas construídas como hipótese substantiva do autor. Nenhuma alteração do artigo foi solicitada.

**Reprodução.** [Contas](../2026-12-18_ia_distribuicoes_contas.md) e [fontes](../../output/ia_distribuicoes_fontes.zip). Da raiz do pacote, utilizar Python 3.10+ sem otimização e pdfLaTeX com Poppler. Executar em ordem

```sh
python3 -B model/ia_distribuicoes.py
sh model/compilar_ia_distribuicoes.sh
```

Isolamento por trechos com coeficientes racionais, fronteiras testadas e resíduos inferiores a 10⁻¹² para as soluções aceitas. A verificação inclui regressão de quatro exemplos, revisão independente do código antes da execução, conferência de equações e tabelas e leitura visual. O arquivo ia_permanente.py fornece o isolador de raízes e não precisa ser executado separadamente.
