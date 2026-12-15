# Da raiz do projeto, após revisão independente:
# Rscript --vanilla model/verificar_china_m1_m4_boxcox.R
# Parâmetros sintéticos dos contratos em ia_china_m1_m2_financiamento.md,
# ia_china_m3_coercao.md e ia_china_m4_controle.md. Sem simulação aleatória.

destino <- "quality_reports/2026-12-15_china-m1-m4-resultados.md"
stopifnot(dir.exists(dirname(destino)))
beta <- 1
D0 <- 3
kappa <- 4.5
teto <- 14
lambda <- 1/4
W <- c(F = 8, O = 3)
B <- c(F = 0, O = 4)
u <- c(F = 12, O = 6)
q <- pmin(u, 9)
theta <- 1
custo <- 2
stopifnot(theta > 0, theta < min(q))

perto <- function(a, b) stopifnot(all(abs(a - b) < 1e-8))
investir <- function(x) pmin(x, teto)
privado <- function(x) x + investir(x)
fiscal <- function(s) s^2 / (2 * kappa)
escolha <- function(ganho) ifelse(ganho > 1e-10, "O", "F")
tecnologia <- function(x, nu) {
  stopifnot(all(is.finite(x)), all(x > 0), is.finite(nu), nu >= 0)
  if (nu == 1) log(x) else expm1((1 - nu) * log(x)) / (1 - nu)
}

# A firma compara O com F sem subsídio, salvo no exercício da segunda oferta.
# Até o teto, P(x) = 2x. Depois do teto, o apoio adicional só eleva o custo.
contrato <- function(j, A, C, nu, H, recusa = 0) {
  w <- W[[j]]
  reserva <- privado(W[["F"]] + recusa)
  piso <- max(0, (reserva - B[[j]]) / 2 - w)
  limite <- teto - w
  stopifnot(piso <= limite, H > 0, A > 0)
  perto(privado(w + piso) + B[[j]], reserva)
  cpo <- function(s) beta * H^(1 - nu) * (w + s)^(-nu) - s / kappa
  # A raiz positiva não excede κ vezes o benefício marginal em zero.
  raiz <- uniroot(cpo, c(0, 1 + kappa * cpo(0)), tol = 1e-12)$root
  s <- max(piso, min(raiz, limite))
  J <- investir(w + s)
  D <- D0 + beta * (tecnologia(A, nu) - tecnologia(H * J, nu))
  V <- -D - fiscal(s) - lambda * C

  # Busca direta independente, inclusive após a saturação. Acima de 14
  # o investimento já está saturado em ambas as políticas.
  valor <- function(t) {
    -D0 + beta * (tecnologia(H * min(w + t, teto), nu) -
                    tecnologia(A, nu)) - t^2 / (2 * kappa) - lambda * C
  }
  busca <- optimize(valor, c(piso, teto), maximum = TRUE, tol = 1e-11)
  candidatos <- c(piso, limite, teto, busca$maximum)
  valores <- vapply(candidatos, valor, numeric(1))
  erro_s <- abs(s - candidatos[which.max(valores)])
  erro_V <- abs(V - max(valores))
  stopifnot(erro_s < 2e-6, erro_V < 1e-9, privado(w + s) + B[[j]] >= reserva - 1e-10)
  if (nu == 0) {
    perto(s, max(piso, min(kappa * beta * H, limite)))
    perto(D, D0 + beta * (A - H * J))
  }
  if (nu == 1) {
    perto(s, max(piso, min((sqrt(w^2 + 4 * beta * kappa) - w) / 2, limite)))
    perto(D0 + beta * log(A / ((exp(D0 / beta) * A / J) * J)), 0)
  }
  list(s = s, J = J, D = D, V = V, piso = piso, es = erro_s, ev = erro_V)
}

resolver <- function(caso, nu, H, segunda = FALSE) {
  rho <- if (caso == "M2") 0 else 1/2
  alfa <- switch(caso, M2 = 0, M3a = 0, M3b = 1/4, M3c = 1)
  C <- rho * q
  preco <- u - alfa * C
  stopifnot(all(preco > custo), all(preco - custo < teto))
  A <- investir(preco - custo)
  F <- contrato("F", A[["F"]], C[["F"]], nu, H)
  O <- contrato("O", A[["O"]], C[["O"]], nu, H, if (segunda) F$s else 0)
  perto(O$piso, 3 + if (segunda) F$s else 0)
  bruto <- F$D - O$D
  adicional <- fiscal(O$s) - fiscal(F$s)
  diplomacia <- lambda * (C[["F"]] - C[["O"]])
  G <- bruto - adicional + diplomacia
  perto(G, O$V - F$V)
  data.frame(caso, nu, H, pF = preco[["F"]], pO = preco[["O"]],
             AF = A[["F"]], AO = A[["O"]], CF = C[["F"]], CO = C[["O"]],
             sF = F$s, sO = O$s, JF = F$J, JO = O$J, DF = F$D, DO = O$D,
             VF = F$V, VO = O$V, bruto, adicional, diplomacia, G,
             politica = escolha(G), pisoO = O$piso,
             es = max(F$es, O$es), ev = max(F$ev, O$ev))
}

grade <- expand.grid(caso = c("M2", "M3a", "M3b", "M3c"), nu = 0:2,
                     H = c(0.5, 1, 2), stringsAsFactors = FALSE)
resultados <- do.call(rbind, Map(resolver, grade$caso, grade$nu, grade$H))
base <- subset(resultados, H == 1)
linear <- subset(base, nu == 0)
perto(linear$G, c(1, 11/8, 1, -1/8))
perto(linear$AF, c(10, 10, 8.875, 5.5))
perto(linear$AO, c(4, 4, 3.25, 1))
perto(linear$CF, c(0, 4.5, 4.5, 4.5))
perto(linear$CO, c(0, 3, 3, 3))
logs <- subset(base, nu == 1)
logs$HF <- exp(D0 / beta) * logs$AF / logs$JF
logs$HO <- exp(D0 / beta) * logs$AO / logs$JO
todos_log <- subset(resultados, nu == 1)
ref <- logs[match(todos_log$caso, logs$caso), ]
for (campo in c("sF", "sO", "bruto", "G")) perto(todos_log[[campo]], ref[[campo]])
for (campo in c("DF", "DO")) perto(todos_log[[campo]], ref[[campo]] - beta * log(todos_log$H))
segunda <- resolver("M2", 1, 1, segunda = TRUE)
segunda$caso <- "Segunda"

# M4. Custos por oportunidade, com g = f = 1 e perdas 1 (oculta) e 7 (pública).
etaF <- 0.2
tau <- 0.5
perda <- function(eta) {
  mu <- pmin(1, tau / eta)
  mu + 6 * eta * mu^2
}
LF <- perda(etaF)
perto(LF, 2.2)
controle <- function(y, gamma) {
  livre <- perda(y) - LF
  piso <- gamma * (y - etaF)
  eta <- ifelse(livre <= piso + 1e-12, y, etaF)
  custo <- pmin(livre, piso)
  perto(custo, perda(eta) + gamma * (y - eta) - LF)
  data.frame(y, gamma, livre, piso, eta, custo)
}
m4 <- with(expand.grid(y = c(0.3, 0.5, 0.8, 1), gamma = c(7, 3)), controle(y, gamma))
perto(m4$custo, c(0.6, 1.8, 0.3, -0.2, 0.3, 0.9, 0.3, -0.2))
ganho <- function(n, id) base$G[base$nu == n & base$caso == id]
Glog <- ganho(1, "M3b")
m4$linear <- ganho(0, "M3b") - m4$custo
m4$log0 <- ganho(1, "M3a") - m4$custo
m4$log25 <- Glog - m4$custo
m4$log1 <- ganho(1, "M3c") - m4$custo
m4$nu2 <- ganho(2, "M3b") - m4$custo
m4$escolha <- escolha(m4$log25)
principal <- subset(logs, caso == "M3b")
m4$VF <- principal$VF - LF
m4$VO <- principal$VO - LF - m4$custo
perto(m4$VO - m4$VF, m4$log25)

# Faixa em que o governo escolhe F, incluindo as igualdades.
Tlog <- LF + Glog
stopifnot(Glog > 0, perda(1) < Tlog, Tlog < perda(tau))
y1 <- etaF + Glog / 6
y2 <- tau * perda(tau) / Tlog
critico <- Glog / (y2 - etaF)
faixas <- data.frame(gamma = c(7, 3, critico))
faixas$inicio <- pmax(y1, etaF + Glog / faixas$gamma)
faixas$fim <- y2
for (i in seq_len(nrow(faixas))) {
  extremos <- c(faixas$inicio[i], faixas$fim[i])
  perto(controle(extremos, faixas$gamma[i])$custo, Glog)
}
perto(faixas$inicio[3], y2)

# Relatório gravado somente após as verificações.
num <- function(x) formatC(x, format = "f", digits = 6, decimal.mark = ",")
tabela <- function(dados, campos, titulos) {
  d <- dados[campos]
  stopifnot(length(titulos) == ncol(d), !anyNA(d))
  for (k in seq_along(d)) if (is.numeric(d[[k]])) d[[k]] <- num(d[[k]])
  linha <- function(x) paste0("| ", paste(x, collapse = " | "), " |")
  c("", linha(titulos), linha(rep("---", ncol(d))), apply(d, 1, linha), "")
}
contratos <- function(d) tabela(d,
  c("caso","nu","sF","sO","JF","JO","DF","DO","VF","VO"),
  c("Caso","ν","s* F","s* O","J F","J O","D F","D O","V F","V O"))
comparar <- function(d) tabela(d,
  c("caso","nu","H","bruto","adicional","diplomacia","G","politica"),
  c("Caso","ν","H","D F − D O","Fiscal O − F","Diplomacia","G","Escolha"))
erros <- rbind(resultados, segunda)
relatorio <- c(
  "# China e abertura dos pesos em M1 a M4", "",
  "15/12/2026. Exercícios sintéticos. Reproduzir da raiz com `Rscript --vanilla model/verificar_china_m1_m4_boxcox.R`.", "",
  "M2 reúne M1 e M2 sem disputa. M3a, M3b e M3c usam ρ = 1/2 e α igual a 0, 1/4 e 1. Há compra e acordo em ambas as políticas. F mantém os pesos fechados e O publica. Cada coluna de política é condicional à sua implementação.", "",
  "A distância D é 3 + f(A) − f(HJ), com f(x) = ln(x) se ν = 1 e (x^(1−ν) − 1)/(1−ν) nos demais casos. A e J são investimentos americano e chinês. O caixa chinês é 8 em F e 3 em O, o teto é 14 e os pisos de apoio são 0 e 3. Em M3, C é a concessão esperada integral. O preço desconta αC uma única vez.", "",
  "## Tabela 1. Preços, investimentos americanos e concessões esperadas",
  tabela(logs, c("caso","pF","pO","AF","AO","CF","CO"),
         c("Caso","Preço F","Preço O","A F","A O","C F","C O")),
  "## Tabela 2. Contratos ótimos com H = 1", "",
  "O valor do governo antes da etapa doméstica é V = −D − s²/9 − C/4. D positivo indica liderança americana.",
  contratos(base),
  "## Tabela 3. Ganho de abrir antes dos custos domésticos", "",
  "G soma o ganho tecnológico bruto e a concessão evitada ponderada por λ = 1/4, descontando o custo fiscal adicional. O governo fecha em empate.",
  comparar(base),
  "## Tabela 4. H mínimo para paridade no caso logarítmico", "",
  "Aos investimentos da tabela 2, o limiar é exp(3) A/J. Com log, mudar H desloca as duas distâncias por −ln(H) sem mudar os subsídios nem o ganho de abrir.",
  tabela(logs, c("caso","HF","HO"), c("Caso","H mínimo F","H mínimo O")),
  "## Tabela 5. Sensibilidade a H em M2 e em M3 com α = 1/4", "",
  "A tabela 3 contém H = 1. Os contratos são reotimizados.",
  comparar(subset(resultados, H != 1 & caso %in% c("M2","M3b"))),
  "## Tabela 6. M4 com H = 1 e custo unitário de controle γ", "",
  "Livre e Piso são perdas adicionais sobre o fechamento, com acesso y ou reduzido a 0,2. O menor custo determina o acesso η sob publicação. V F e V O já incorporam a perda doméstica total. A escolha e os valores usam log e α = 1/4.",
  tabela(m4, c("gamma","y","livre","piso","eta","custo","VF","VO","log25","escolha"),
         c("γ","y","Livre","Piso","η","Adicional","V F","V O","G líquido","Escolha")),
  "## Tabela 7. Ganho líquido em M4 sob outras hipóteses", "",
  "Nas colunas linear e ν = 2, α = 1/4. A China abre apenas com ganho positivo.",
  tabela(m4, c("gamma","y","linear","log0","log25","log1","nu2"),
         c("γ","y","Linear","Log α = 0","Log α = 1/4","Log α = 1","ν = 2")),
  "## Tabela 8. Intervalos de fechamento em M4 sob log e α = 1/4", "",
  paste0("Sem controle, as raízes são ", num(y1), " e ", num(y2),
         ". Incluem-se os extremos. Na última linha só há fechamento no ponto de empate. Abaixo desse γ crítico a China sempre abre."),
  tabela(faixas, c("gamma","inicio","fim"), c("γ","Início","Fim")),
  "## Tabela 9. Segunda oferta após recusa em M2 sob log e H = 1", "",
  paste0("A firma compara a abertura com F financiado. O ganho privado futuro é 4 em O e zero em F. O piso passa a 3 + s* F = ",
         num(segunda$pisoO), ". O ganho líquido de abrir é ", num(segunda$G), ". Escolha ", segunda$politica, "."),
  contratos(segunda),
  "## Verificações", "",
  paste0("Em ", 2 * nrow(erros), " contratos, os maiores desvios entre a raiz projetada e a maximização direta com extremos foram ",
         formatC(max(erros$es), format = "e", digits = 3, decimal.mark = ","), " no subsídio e ",
         formatC(max(erros$ev), format = "e", digits = 3, decimal.mark = ","), " no valor."), "",
  "Passaram as verificações de participação, vendas, concessões, caso linear, solução analítica logarítmica, cancelamento de H, decomposição dos ganhos, custos incrementais e empates nos limites de M4. As decisões usam valores sem arredondamento de exibição e tolerância de 10⁻¹⁰ para empate entre políticas.", "",
  R.version.string
)
writeLines(enc2utf8(relatorio), destino, useBytes = TRUE)
