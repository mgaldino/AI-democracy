# LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m5.R
# Interface congelada em model/ia_china_m5_contrato.md, tabela 2.
destino <- "quality_reports/2026-12-15_china-m5-resultados.md"
stopifnot(dir.exists(dirname(destino)))
delta <- 0.9
g <- 1.6
rodada <- data.frame(b = c(4, 10), A = c(8.875, 3.25), Y = c(4.5, 3))
W <- c(F = 8, O = 3)
piso <- c(F = 0, O = 3)
sF <- (sqrt(82) - 8) / 2
fluxo <- c(F = sF, O = 3)
NF <- 8 + sF
Tfis <- function(s) s^2 / 9
dist <- function(A, N, H = 1) 3 + log(A / (H * N))
perto <- function(a, b) stopifnot(all(abs(a - b) < 1e-8))

B <- log(8.875 / 3.25) + 0.375
extra <- Tfis(3) - Tfis(sF)
K <- log(NF / 6) + extra
G <- B - K
alvo <- 8.875 * exp(3 - 2.9)
sP <- alvo - 8
E <- Tfis(sP) - Tfis(sF) - log(alvo / NF)
sigR <- G / 0.3
sigN <- (G - E * (1 - delta) / delta) / 0.3
sigC <- (G + delta * B) / ((1 + delta) * 0.3)
stopifnot(0 < sigN, sigN < sigR, sigR < 1, sigC > 1,
          NF < alvo, alvo <= 14, 14 * 0.5 < alvo)

# Os treinos superam até o teto da data anterior. A cópia com uma geração
# de idade em d = 4 vem de treino com N >= 6 e de abertura que induziu b = 10.
antiga <- function(idade, N) dist(3.25, N) + idade * g
stopifnot(g + log(3.25 / 14) > 0, g + log(0.5 * 6 / 14) > 0,
          antiga(1, 14) > 2.9, antiga(2, 14) > 4,
          dist(8.875, 6) <= 4, antiga(1, 6) <= 4,
          dist(8.875, NF) > 2.9)

# Para uma continuação fixa, o fluxo é estritamente côncavo até o teto.
# Se a aptidão já vem com o ótimo de fluxo, abrir mão dela não ajuda:
# o governo pode manter F. Abaixo do piso de participação vale F,0.
acoes <- function(d, H) {
  curto <- d == 2.9
  estados <- if (curto) c("00", "01", "10", "11") else c("00", "10", "11")
  referencia <- -dist(8.875, NF, H) - Tfis(sF) - 4.5 / 4
  linhas <- list()
  for (e in estados) {
    um <- substr(e, 1, 1) == "1"
    dois <- substr(e, 2, 2) == "1"
    z <- if (curto) dois else um
    for (j in c("F", "O")) {
      abre <- j == "O"
      forte <- if (curto) abre && um else abre || dois
      m <- rodada[if (forte) 2 else 1, ]
      nmin <- m$A * exp(3 - d) / H
      w <- W[[j]]
      s <- c(piso[[j]], fluxo[[j]])
      if (curto && nmin <= 14) s <- c(s, max(piso[[j]], nmin - w))
      s <- sort(unique(s))
      N <- pmin(w + s, 14)
      D <- dist(m$A, N, H)
      apta <- N >= nmin - 1e-12
      stopifnot(all(apta == (D <= d + 1e-12)))
      proximo <- if (curto) paste0(as.integer(apta), as.integer(z || abre)) else
        paste0(as.integer(z || abre), as.integer(abre))
      linhas[[length(linhas) + 1L]] <- data.frame(
        e, j, s, b = m$b, N, D, proximo, estreia = abre && !z,
        ganho = -D - Tfis(s) - m$Y / 4 - referencia, stringsAsFactors = FALSE)
    }
  }
  tab <- do.call(rbind, linhas)
  stopifnot(all(tab$proximo %in% estados))
  perto(tab$ganho[tab$j == "O" & tab$s == 3 & tab$b == 10], G)
  tab
}

# Valor relativo ao fluxo F, b = 4, sF e ao custo perpétuo já herdado.
# A estreia paga o valor presente de toda a perda informacional, uma vez.
resolver <- function(tab, sigma) {
  grupos <- split(seq_len(nrow(tab)), tab$e)
  v <- setNames(numeric(length(grupos)), names(grupos))
  u <- tab$ganho - tab$estreia * 0.3 * sigma / (1 - delta)
  avaliar <- function(v) u + delta * v[tab$proximo]
  maximos <- function(q) vapply(grupos, function(i) max(q[i]), numeric(1))
  for (it in seq_len(2000)) {
    novo <- maximos(avaliar(v))
    erro <- max(abs(novo - v))
    v <- novo
    if (erro < 1e-13) break
  }
  q <- avaliar(v)
  residuo <- max(abs(maximos(q) - v))
  stopifnot(residuo < 1e-12)
  # Ordem de geração das ações resolve empates em favor de F e de menor s.
  idx <- vapply(grupos, function(i) i[which(q[i] >= max(q[i]) - 1e-11)[1]], integer(1))
  p <- tab[idx, ]
  perto(q[idx], v)
  stopifnot(!any(p$j == "F" & p$s == 0), !any(p$j == "O" & p$b == 4))
  data.frame(sigma, p, V = unname(v), residuo, row.names = NULL)
}

curta <- acoes(2.9, 1)
fraca <- acoes(2.9, 0.5)
longa <- acoes(4, 1)
stopifnot(any(curta$j == "O" & curta$b == 4), any(curta$j == "F" & curta$s == 0),
          all(fraca$D[fraca$b == 4] > 2.9))
# H = 0,5. Preservar r = 1 com O seria viável, mas custa mais que
# a continuação de uma última venda com alternativa forte.
sBaixo <- 3.25 * exp(0.1) / 0.5 - 3
stopifnot(3 + sBaixo <= 14,
          Tfis(sBaixo) - Tfis(3) - log((3 + sBaixo) / 6) > delta * G)
verificar <- function(sigma) {
  a <- resolver(curta, sigma)
  b <- resolver(fraca, sigma)
  l <- resolver(longa, sigma)
  custo <- 0.3 * sigma / (1 - delta)
  # Valores das trajetórias candidatas, calculados sem iteração.
  perpetuo <- G / (1 - delta)
  entra <- max(0, perpetuo - custo)
  perto(a$V, c(max(0, delta * entra - E), delta * perpetuo - E, entra, perpetuo))
  perto(a$s, c(if (sigma < sigN) sP else sF, sP,
               if (sigma < sigR) 3 else sF, 3))
  perto(b$V, c(0, 0, max(0, G - custo), G))
  ciclo <- (G + delta * B) / (1 - delta^2)
  perto(l$V, c(max(0, ciclo - custo), ciclo, B + delta * ciclo))
  stopifnot(all(l$j == c("O", "O", "F")), all(l$proximo == c("11", "11", "10")))
  list(curta = a, fraca = b, longa = l)
}
cenarios <- lapply(c(0.10, 0.18, 1, sigN, sigR), verificar)
agrupar <- function(nome) do.call(rbind, lapply(cenarios[1:3], `[[`, nome))
pc <- agrupar("curta")
pf <- agrupar("fraca")
pl <- agrupar("longa")

# Um ciclo completo após a entrada. Na fase O a última cópia tem idade 2.
fases <- data.frame(j = c("O", "F"), interna = c(dist(3.25, NF), dist(3.25, 6)),
                    antes = antiga(c(2, 1), NF), depois = antiga(c(0, 1), NF))
perto(fases$interna[c(2, 1)], pl$D[2:3])
stopifnot(fases$antes[1] > 4, all(fases$depois <= 4))

num <- function(x) formatC(x, format = "f", digits = 6, decimal.mark = ",")
tabela <- function(d, rotulos) {
  stopifnot(ncol(d) == length(rotulos), !anyNA(d))
  for (i in seq_along(d)) if (is.numeric(d[[i]])) d[[i]] <- num(d[[i]])
  linha <- function(x) paste0("| ", paste(x, collapse = " | "), " |")
  c("", linha(rotulos), linha(rep("---", ncol(d))), apply(d, 1, linha), "")
}
politica <- function(p) tabela(p[c("sigma","e","j","s","b","D","proximo","V")],
                             c("σ","Estado","Ação","s","b","D seguinte","Próximo","V"))
relatorio <- c(
  "# M5. Publicação, preparo e duração das cópias", "",
  "Exercício sintético de 15/12/2026. [Contrato e tabela 2](../model/ia_china_m5_contrato.md). δ = 0,9 e g = 1,6.", "",
  "V compara a política ótima com o fluxo perpétuo de F em b = 4 e s ótimo estático, mantendo a perda de informação já herdada. A primeira publicação debita 0,3σ/(1 − δ) uma vez. D positivo indica liderança americana.", "",
  "## Tabela 1. Componentes dos ganhos e requisitos de preparo", "",
  "B = ln(8,875/3,25) + 0,375. K = ln(N F/6) + ΔT. G = B − K. E é o gasto fiscal adicional de preparar em F menos o ganho de qualidade chinesa no treino.",
  tabela(data.frame(B, extra, K, G, NF, sP, E, livre = alvo / NF, minimo = alvo / 14),
         c("B","ΔT","K","G","N F","s preparo","E","H sem custo extra","H mínimo viável")),
  "## Tabela 2. Cópia curta com d = 2,9 e H = 1", "",
  paste0("Estado (r,z). A geração atende se r = 1. Há publicação anterior se z = 1. Sem publicação anterior, preparar desde r = 0 exige σ < ",
         num(sigN), ". Publicar desde r = 1 exige σ < ", num(sigR),
         ". Os limites são [G − E(1 − δ)/δ]/0,3 e G/0,3. Em empate prevalecem F e a menor transferência."),
  politica(pc),
  paste0("Com H = 0,5, desde r = 0 o teto impede o preparo. Desde r = 1 seria possível preservar aptidão publicando com s = ",
         num(sBaixo), ", mas a continuação não cobre o custo. Nos três valores de σ, só o estado 11 publica, uma última vez."),
  "## Tabela 3. Duas rodadas com d = 4 e H = 1", "",
  paste0("Estado (z,k). A cópia anterior atende se k = 1. Desde 00 a entrada exige σ < (G + δB)/[0,3(1 + δ)] = ",
         num(sigC), ", acima de todo σ admissível. A trajetória é 00 → 11 → 10 → 11 e repete as duas últimas fases."),
  politica(pl),
  "## Tabela 4. Distâncias no ciclo de duas rodadas", "",
  "Distâncias correntes dos EUA à geração chinesa interna e à melhor cópia pública antes e depois de decidir. A primeira entrada, sem cópia anterior, fica fora do ciclo.",
  tabela(fases, c("Ação","Interna","Pública antes","Pública depois")),
  "## Verificações", "",
  paste0("A distância mínima de uma cópia de idade 1 é ", num(antiga(1, 14)),
         " e de idade 2 é ", num(antiga(2, 14)),
         ". Em d = 4, a distância máxima da cópia de idade 1 após abrir com N ≥ 6 é ",
         num(antiga(1, 6)), ". Valem as condições iniciais do contrato."), "",
  paste0("Maior resíduo absoluto de Bellman nos três σ por cenário, na ordem curto, curto com H = 0,5 e duas rodadas, ",
         paste(formatC(c(max(pc$residuo), max(pf$residuo), max(pl$residuo)),
                       format = "e", digits = 3, decimal.mark = ","), collapse = " / "), "."), "",
  "A iteração foi confrontada com as somas descontadas das trajetórias, inclusive nos dois limiares de entrada do caso curto. As ações incluem ausência de oferta e publicação sem melhora comercial. Tolerância de empate de 10⁻¹¹.", "",
  "Reproduzir da raiz com `LC_ALL=pt_BR.UTF-8 LANG=pt_BR.UTF-8 Rscript --vanilla model/verificar_china_m5.R`.", "",
  R.version.string)
writeLines(enc2utf8(relatorio), destino, useBytes = TRUE)
