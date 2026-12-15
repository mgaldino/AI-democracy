# Auditoria independente das notas M1–M4 sobre a abertura de pesos

15/12/2026. **Resultado favorável no domínio declarado.** A tecnologia logarítmica muda a escolha de financiamento em M2 e o sinal do efeito da incidência diplomática no exemplo de M3. Os limiares de M4 incorporam o novo ganho externo. As conclusões são condicionais ao jogo proposto. Não identifiquei divergência substantiva entre as notas examinadas e os resultados sintéticos.

## Escopo e versões

Refiz à mão as derivações, os sinais e as contas centrais. Confrontei os exemplos com as nove tabelas do relatório, com verificações pontuais das sensibilidades. Não executei código analítico nem repliquei independentemente os 74 contratos ou os erros máximos declarados no relatório. Não validei as fontes empíricas, a calibração ou a apresentação renderizada.

**Tabela 1. Arquivos revisados a partir da raiz do projeto e respectivos SHA-256.**

| Arquivo | SHA-256 |
|---|---|
| model/ia_china_m1_m2_financiamento.md | d9b1df54c0c4009d47e1c4bb23d0a3f3db0e9845481ae2c2199c0e6871baa5b0 |
| model/ia_china_m3_coercao.md | eeb963a7acf507d96bda0a1e7ca5d4c0e965573226c41d29097c1dd8e51ae967 |
| model/ia_china_m4_controle.md | 1bfe3281f6d3e494a04017032abbc72207683a924a621a7e45a283e56d01b35c |
| quality_reports/2026-12-15_china-m1-m4-resultados.md | e174dd6364fea90a27dfebb624359d8f39ee69bbc149fc1e662bb3d8fa0a1b58 |

## M1 e M2

O retorno privado líquido da escolha de investimento é $x-I+2I=x+I$. A firma investe até esgotar o caixa ou atingir o teto. Com fechamento sem segunda oferta, $2(3+s)+4\ge16$ dá o piso de 3, menor que os 5 necessários para recompor o investimento original. A hipótese de que o retorno monetário privado permanece fixo sustenta essa separação entre investimento e capacidade.

Para $N=W_j+s$ antes do teto, o ganho marginal do governo é $\beta H^{1-\nu}N^{-\nu}$. O custo marginal $s/\kappa$ cresce estritamente. A raiz interior é única e positiva. Primeiro se limita a raiz pelo gasto adicional até o teto, depois se impõe o piso de participação, mesmo que exceda esse gasto. Na log, $s_F^*=(\sqrt{82}-8)/2$ e a raiz aberta fica abaixo de 3. A primeira oferta dá $N_F\simeq8,528$, $N_O=6$, vantagem tecnológica de aproximadamente 0,565 e custo fiscal adicional de aproximadamente 0,969. Fecha. Com segunda oferta o piso aberto cresce para $3+s_F^*$, permanece vinculante e o ganho cai para aproximadamente $-0,703$ (tabelas 2, 3 e 9).

A paridade exige $f_\nu(H\bar I)\ge f_\nu(A_j)+D_0/\beta$. Para $\nu>1$, o limite superior da imagem é inatingível. Na log, $H_j^{alc}=e^3A_j/N_j$ no exemplo, cerca de 23,55 e 13,39 em M2 (tabela 4). Com $H=1$, até o menor alvo $4e^3$ excede o teto de 14. As fórmulas de razão requerem investimento positivo. A continuação sem treino pelo nível herdado evita avaliar $\ln 0$. A comparação de capacidades pressupõe que uma geração treinada efetivamente determina o nível, sem uma opção adicional de reter a melhor entre a nova e a antiga.

O efeito direto de $H$ no ganho bruto com investimentos fixos é $\beta H^{-\nu}(N_O^{1-\nu}-N_F^{1-\nu})$. O envelope fornece a mesma expressão para o ganho **líquido** otimizado com oferta única. A diferença bruta reotimizada requer ainda as respostas dos investimentos. Na segunda oferta um piso móvel vinculante altera o envelope, exceto quando independe de $H$, como na log. A tabela 5 respeita essas distinções. No caso linear com $H=2$, os subsídios são 6 e 9, a vantagem bruta em M2 é 2 e o custo adicional é 5. Na log o ganho líquido permanece constante. Em $\nu=2$ ele cresce na grade exibida.

## M3

O preço irrecuperável sai da decisão diplomática. A empresa arca com a fração $\alpha$ da concessão e com a perda integral do serviço em caso de corte. O governo importador considera o custo nacional integral. A distinção depende da ausência de veto inicial do governo. A ameaça requer $\theta>0$. No empate entre acordo e suspensão, o acordo prevalece. Sem venda ou com suspensão não se contabiliza concessão realizada.

Com vendas estritamente lucrativas, acordo crível nas duas políticas e investimentos abaixo do teto, a contribuição do preço a $\partial G/\partial\rho$ é $\beta\alpha(q_O/A_O^\nu-q_F/A_F^\nu)$. Soma-se $\lambda(q_F-q_O)$ pela concessão efetiva. Na derivada em $\alpha$ o multiplicador do parêntese é $\beta\rho$ e não há termo diplomático direto. Na log o numerador comum é $6(10-9\alpha\rho)-9(4-6\alpha\rho)=24$. O sinal se inverte em relação à base linear no exemplo. Com caixa externo, passa a $24-3L$, sujeito à verificação do teto. As derivadas não atravessam a fronteira de venda a lucro zero.

Nas tabelas 1–3, as concessões esperadas são 4,5 e 3 nas três incidências. O ganho logarítmico é $\ln[(10-4,5\alpha)/(4-3\alpha)]-K_1+0,375$. Para $\alpha=0,1/4,1$, respectivamente, é aproximadamente $-0,029$, $0,059$ e $0,759$. O impacto da concessão sobre a receita já está no preço. O benefício político da concessão evitada é separado.

## M4

A verificação condicional ao desvio ocorre com probabilidade $\eta\mu$, e a prova incondicional com $\eta\mu^2$. A mistura exige $\eta\mu=\tau$ acima do limiar. Na igualdade $\eta=\tau$, só $\mu=1$ é consistente. O objetivo doméstico é afim até o limiar e estritamente decrescente depois, já com o custo linear de restringir. Basta comparar piso e capacidade livre. A autoridade prefere menos restrição em empate e fecha em empate entre políticas.

Com $G\simeq0,058964$ e perda de base 2,2, as raízes livres são $0,2+G/6$ e $2/(2,2+G)$. A restrição eleva o limite inferior para o maior entre a primeira raiz e $0,2+G/\gamma$. Isso reproduz as faixas das tabelas 6–8 e o ponto crítico $\gamma\simeq0,086033$. Em $y=0,205$ e $\gamma=7$, a perda incremental é 0,03 e o ganho líquido é aproximadamente 0,029. Em $y=0,5$, mesmo a restrição ao custo de 0,9 com $\gamma=3$ é cara demais para justificar abrir. As ações de controle são condicionais à publicação.

Na extensão de tipo privado, $\mu=1-\eta\mu$ e a perda é $(1+7\eta)/(1+\eta)^2$. A derivada positiva máxima no domínio é $25/12<7$. O custo incremental cresce até $3/8$ e termina em $1/3$. O exemplo com $\alpha=1/4$ não reabre. Para $G=7/20$, resolver a equação de M3 dá a incidência especificada na nota. A equação de indiferença doméstica é $121y^2-178y+61=0$, com as duas raízes indicadas. Esta conferência é analítica e independente da grade do relatório.

O elo político exige que o centro possa financiar a publicação sem controlar gratuitamente todas as cópias, que a prova obrigue a correção e que o custo doméstico seja separável do subsídio. A decisão do centro, nessas condições, não identifica a preferência de uma elite entre democracia e autocracia. As inversões descrevem comparações entre ambientes, sem estabelecer uma sequência temporal.
