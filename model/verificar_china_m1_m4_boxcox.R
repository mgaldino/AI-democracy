# Da raiz do projeto, após revisão independente:
# LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m1_m4_boxcox.R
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

# M4. O titular decide sobre a publicação. O dano S se aplica só fora do cargo.
etaF <- 0.2
R <- 1
S <- 1
Glog <- logs$G[logs$caso == "M3b"]
cargo <- function(eta, sigma) {
  stopifnot(all(eta >= 0 & eta <= 1), all(sigma >= 0 & sigma <= 1))
  q <- sigma * eta
  dentro <- R * (1 - q)
  fora <- -S * (1 - q)
  diferenca <- dentro - fora
  perto(diferenca, (R + S) * (1 - q))
  data.frame(sigma, eta, q, dentro, fora, diferenca)
}
valores <- with(expand.grid(eta = c(0, 0.5, 1), sigma = c(0, 0.5, 1)),
                cargo(eta, sigma))
perto(valores$diferenca[valores$sigma == 0], R + S)
perto(valores$dentro[valores$q == 1], 0)
perto(valores$fora[valores$q == 1], 0)
stopifnot(sum(valores$q == 1) == 1)

# Sem restrições internas, o acesso efetivo sob abertura é y.
m4 <- expand.grid(y = c(etaF, 0.5, 1), sigma = c(0, 0.1, 1))
m4$custo <- R * m4$sigma * (m4$y - etaF)
perto(m4$custo, cargo(etaF, m4$sigma)$dentro - cargo(m4$y, m4$sigma)$dentro)
m4$liquido <- Glog - m4$custo
m4$politica <- escolha(m4$liquido)
perto(m4$liquido[m4$sigma == 0 | m4$y == etaF], Glog)
stopifnot(all(m4$politica[m4$y == 0.5] == c("O", "O", "F")))
for (grupo in c("sigma", "y")) {
  for (serie in split(m4$liquido, m4[[grupo]])) stopifnot(all(diff(serie) <= 0))
}
sigma_limite <- Glog / (R * (0.5 - etaF))
teste <- sigma_limite + c(-1e-5, 0, 1e-5)
stopifnot(min(teste) > 0, max(teste) < 1,
          all(escolha(Glog - R * teste * (0.5 - etaF)) == c("O", "F", "F")))

# Com controle, o titular minimiza a perda do benefício e o custo de restringir.
controle <- function(gamma, sigma = 1, y = 0.5) {
  stopifnot(all(gamma >= 0), y >= etaF, y <= 1)
  eta <- ifelse(gamma < R * sigma, etaF, y)
  restricao <- gamma * (y - eta)
  custo <- pmin(R * sigma, gamma) * (y - etaF)
  perto(custo, cargo(etaF, sigma)$dentro - cargo(eta, sigma)$dentro + restricao)
  liquido <- Glog - custo
  data.frame(gamma, eta, restricao, custo, liquido, politica = escolha(liquido))
}
restricoes <- controle(c(0, 0.1, 1, 7))
perto(restricoes$eta, c(etaF, etaF, 0.5, 0.5))
perto(restricoes$custo, c(0, 0.03, 0.3, 0.3))
stopifnot(all(diff(restricoes$liquido) <= 0),
          all(controle(R * teste)$politica == c("O", "F", "F")))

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
  "15/12/2026. Exercícios sintéticos. Reproduzir da raiz com `LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m1_m4_boxcox.R`.", "",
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
  "## Tabela 6. M4 sem restrição doméstica", "",
  paste0("Em M3b com log e H = 1, G = ", num(Glog),
         ". A probabilidade de informação pública verificável é 0,2 em F e y em O. Dada a informação, σ é a chance de impedir ou reverter o abuso. O titular perde Rσ(y − 0,2), com R = 1."), "",
  paste0("Em y = 0,5, o titular abre com σ = 0,1 e fecha com σ = 1. Abre abaixo de σ = ",
         num(sigma_limite), " e fecha no limiar e acima dele."),
  tabela(m4, c("sigma","y","custo","liquido","politica"),
         c("σ","y","Perda do titular","Ganho líquido","Escolha")),
  "## Tabela 7. Restrição opcional com σ = 1 e y = 0,5", "",
  "Sob abertura, reduzir a probabilidade a η custa γ(y − η). O custo total inclui a perda do titular. Em empate ele prefere não restringir.",
  tabela(restricoes, c("gamma","eta","restricao","custo","liquido","politica"),
         c("γ","η sob O","Restrição","Custo total","Ganho líquido","Escolha")),
  "## Tabela 8. Valor do cargo com benefício R = 1 e dano rival S = 1", "",
  "O abuso é impedido ou revertido com probabilidade q = ση. Fora do cargo, o titular de hoje sofreria o dano causado pelo rival. Esse dano entra na diferença entre posições. Apenas R entra na decisão de publicar.",
  tabela(valores, c("sigma","eta","q","dentro","fora","diferenca"),
         c("σ","η","q","No cargo","Fora do cargo","Diferença")),
  "## Tabela 9. Segunda oferta após recusa em M2 sob log e H = 1", "",
  paste0("A firma compara a abertura com F financiado. O ganho privado futuro é 4 em O e zero em F. O piso passa a 3 + s* F = ",
         num(segunda$pisoO), ". O ganho líquido de abrir é ", num(segunda$G), ". Escolha ", segunda$politica, "."),
  contratos(segunda),
  "## Verificações", "",
  paste0("Em ", 2 * nrow(erros), " contratos, os maiores desvios entre a raiz projetada e a maximização direta com extremos foram ",
         formatC(max(erros$es), format = "e", digits = 3, decimal.mark = ","), " no subsídio e ",
         formatC(max(erros$ev), format = "e", digits = 3, decimal.mark = ","), " no valor."), "",
  "Passaram as verificações de participação, vendas, concessões, caso linear, solução logarítmica, cancelamento de H e decomposição dos ganhos. Em M4 foram conferidos monotonicidade, limiares, empates, informação sem ação e q = 1. As decisões usam valores sem arredondamento de exibição e tolerância de 10⁻¹⁰ para empate entre políticas.", "",
  R.version.string
)
writeLines(enc2utf8(relatorio), destino, useBytes = TRUE)
