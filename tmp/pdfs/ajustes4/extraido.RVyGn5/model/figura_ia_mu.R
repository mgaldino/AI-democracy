# Figura 3 e controles da Proposição 2. Executar da raiz após figura_ia_reacao.R.
# Todas as grandezas são sintéticas. Os limites analíticos estão em A.8.
stopifnot(requireNamespace("ggplot2", quietly = TRUE))
dir.create("figures", showWarnings = FALSE)
dir.create("quality_reports", showWarnings = FALSE)
h <- 0.05
b_f <- 0.628
b_o <- 0.56
perda_f <- 0.50
perda_o <- 0.36
alinhamento <- function(n, perda) 2 * perda * n * (1 - n)
despesa <- function(n) n - n^2 / 2
limiar <- function(n, perda) {
  a <- alinhamento(n, perda)
  (1 - a) * despesa(n) / a
}
perda_cond <- function(n, perda) perda * (1 - n) * (1 - alinhamento(n, perda))
faixa <- function(b, perda) {
  r <- stats::uniroot(function(n) n + perda_cond(n, perda) - b,
                      c(b - perda, b), tol = 1e-14)$root
  data.frame(b = b, perda = perda, r = r,
             inicio = limiar(r, perda) + h, fim = limiar(b, perda) - h)
}
fechado <- faixa(b_f, perda_f)
aberto <- faixa(b_o, perda_o)
dados <- utils::read.csv("figures/ia_reacao.csv")
stopifnot(nrow(dados) == 221, !anyNA(dados), all(vapply(dados, is.numeric, logical(1))),
          all(diff(dados$perda) > 0), abs(dados$perda[1] - 0.25) < 1e-12,
          abs(tail(dados$perda, 1) - perda_o) < 1e-12)
abertos <- do.call(rbind, lapply(dados$perda, function(x) faixa(b_o, x)))
critica <- stats::uniroot(function(x) perda_cond(fechado$r, x) - (b_o - fechado$r),
                          c(0.25, 0.36), tol = 1e-14)$root
stopifnot(abs(fechado$r - 0.40) < 1e-12,
          max(abs(abertos$r - dados$mantida)) < 1e-10,
          all(diff(abertos$inicio) < 0), all(diff(abertos$fim) < 0),
          h < fechado$inicio, fechado$inicio < fechado$fim,
          all(fechado$fim < abertos$inicio), all(abertos$inicio < abertos$fim),
          all((abertos$r < fechado$r) == (abertos$perda > critica)),
          abs(faixa(b_o, critica)$r - fechado$r) < 1e-11)

# Conferir o resíduo original e a inversão da probabilidade em A.8.
conferir <- function(linha) {
  b <- linha$b
  perda <- linha$perda
  grade <- seq(linha$r, b, length.out = 301)
  q <- perda_cond(grade, perda)
  peso <- (b - grade) / q
  media <- limiar(grade, perda) - h + 2 * h * peso
  prob <- stats::punif(limiar(grade, perda), media - h, media + h, lower.tail = FALSE)
  u <- 1 - linha$r
  cota <- 0.5 / perda / (2 * u^2) - u - 2 * h / perda_cond(b, perda)
  stopifnot(cota > 0, all(diff(media) > 0),
            max(abs(grade + prob * q - b)) < 1e-11,
            abs(media[1] - linha$inicio) < 1e-11,
            abs(tail(media, 1) - linha$fim) < 1e-11)
  cota
}
regimes <- rbind(fechado, abertos)
regimes$cota <- vapply(seq_len(nrow(regimes)), function(k) conferir(regimes[k, ]), numeric(1))
stopifnot(all(is.finite(as.matrix(regimes))), !anyDuplicated(regimes))
utils::write.csv(regimes, "figures/ia_mu_limites.csv", row.names = FALSE)

# Intervalos com adoção única. O último continua indefinidamente.
intervalos <- data.frame(
  inicio = c(h, fechado$fim, aberto$fim), fim = c(fechado$inicio, aberto$inicio, Inf),
  inclui_inicio = c(TRUE, FALSE, FALSE), inclui_fim = FALSE,
  n_f = c(b_f, fechado$r, fechado$r), n_o = c(b_o, b_o, aberto$r)
)
intervalos$delta_pp <- 100 * (intervalos$n_o - intervalos$n_f)
stopifnot(all(sign(intervalos$delta_pp) == c(-1, 1, -1)),
          all(intervalos$inicio < intervalos$fim), !anyNA(intervalos))
utils::write.csv(intervalos, "figures/ia_mu.csv", row.names = FALSE)

# Conferência das decisões e dos pagamentos nos três exemplos e na agregação.
valores <- function(mu, linha, n) {
  a <- alinhamento(n, linha$perda)
  t <- limiar(n, linha$perda)
  pi <- stats::punif(t, mu - h, mu + h, lower.tail = FALSE)
  stopifnot(all(pi %in% c(0, 1)),
            max(abs(n + pi * perda_cond(n, linha$perda) - linha$b)) < 1e-11)
  data.frame(a = pi * a, u = n + pi * a * (mu - t))
}
mu <- c(0.35, 1.5, 2)
vf <- valores(mu, fechado, intervalos$n_f)
vo <- valores(mu, aberto, intervalos$n_o)
g <- 0.60 * (vf$a - vo$a)
ganho <- vo$u - vf$u
pesos <- c(0, 0.82, 0.18)
custo <- 0.12
china <- sum(pesos * g) - custo
eua <- sum(pesos * ganho)
stopifnot(abs(sum(pesos) - 1) < 1e-12, china > 0, eua > 0,
          pesos[2] * g[2] < custo, ganho[3] < 0, ganho[2] > 0)
resumo <- c(
  "# Proposição 2 e Figura 3", "",
  "Exercício teórico sem estimação. Parâmetros de A.7, com perda de 0,36 na figura.",
  "Rodar model/figura_ia_reacao.R e model/figura_ia_mu.R a partir da raiz.", "",
  "| Regime | Perda | r | L | K | Cota inferior para a derivada de M |",
  "|---|---:|---:|---:|---:|---:|",
  with(regimes[c(1, 2, nrow(regimes)), ],
       sprintf("| %s | %.2f | %.10f | %.10f | %.10f | %.8f |",
               c("F", "O", "O"), perda, r, inicio, fim, cota)), "",
  sprintf("Perda crítica no regime de alta valoração = %.10f.", critica),
  "Em cada regime há duas raízes nos extremos de [L,K] e três no interior. Ver a prova A.8.", "",
  "| Média | Fechado | Aberto | Variação em pontos percentuais | Benefício bruto chinês | Washington |",
  "|---|---:|---:|---:|---:|---:|",
  with(intervalos, sprintf("| %.2f | %.9f | %.9f | %+.6f | %.9f | %+.9f |",
                           mu, n_f, n_o, delta_pp, g, ganho)), "",
  sprintf("Média com 82 e 18 mercados, custo mundial por mercado de %.2f. Participação %.9f para %.9f. Ganhos de Pequim %+.9f e Washington %+.9f.",
          custo, sum(pesos * intervalos$n_f), sum(pesos * intervalos$n_o), china, eua),
  sprintf("Contribuição dos 82 mercados por unidade do total = %.8f.", pesos[2] * g[2]),
  sprintf("Contraste privado idealizado a risco zero = %.4f. Diferença entre mercados com e sem abertura na linha intermediária = %.4f.",
          b_o - b_f, b_o - fechado$r), "",
  "Verificados 301 pontos por regime para F e para cada uma das 221 perdas de O. A prova contínua usa desigualdades independentes da grade.",
  "A coluna fim do último intervalo em figures/ia_mu.csv é infinita por construção.",
  R.version.string, paste("ggplot2", utils::packageVersion("ggplot2"))
)
writeLines(resumo, "quality_reports/2026-12-18_ia_mu_contas.md")

# Linhas horizontais sem interpolação nas duas faixas de multiplicidade.
extremo <- 2.40
trechos <- intervalos
trechos$fim[3] <- extremo
trechos$cor <- c("#A63D12", "#00665E", "#A63D12")
trechos$x <- (trechos$inicio + trechos$fim) / 2
trechos$texto <- sprintf("%+.2f", trechos$delta_pp)
trechos$y_texto <- trechos$delta_pp + c(3.6, 2.5, -4.25)
bandas <- rbind(fechado, aberto)
bandas$x <- (bandas$inicio + bandas$fim) / 2
bandas$rotulo <- c("Multiple\nshares\nunder F", "Multiple\nshares\nunder O")
bordas <- data.frame(x = c(fechado$inicio, fechado$fim, aberto$inicio, aberto$fim),
                     y = trechos$delta_pp[c(1, 2, 2, 3)], cor = trechos$cor[c(1, 2, 2, 3)])
marcas <- c(h, 0.50, bordas$x, extremo)
grafico <- ggplot2::ggplot() +
  ggplot2::geom_rect(data = bandas, ggplot2::aes(xmin = inicio, xmax = fim),
                     ymin = -Inf, ymax = Inf, fill = "#E8ECEE") +
  ggplot2::geom_hline(yintercept = 0, linewidth = 0.44, colour = "#45525A") +
  ggplot2::geom_text(data = bandas, ggplot2::aes(x, 8, label = rotulo),
                     size = 2.75, lineheight = 1, colour = "#34434D") +
  ggplot2::geom_segment(data = trechos, ggplot2::aes(x = inicio, xend = fim,
                         y = delta_pp, yend = delta_pp, colour = cor), linewidth = 1.1) +
  ggplot2::geom_point(data = bordas, ggplot2::aes(x, y, colour = cor),
                      shape = 21, size = 2.4, fill = "white", stroke = 0.8) +
  ggplot2::annotate("point", x = h, y = trechos$delta_pp[1], size = 2.4,
                    colour = trechos$cor[1]) +
  ggplot2::annotate("segment", x = extremo - 0.09, xend = extremo,
                    y = trechos$delta_pp[3], yend = trechos$delta_pp[3],
                    arrow = grid::arrow(length = grid::unit(2.2, "mm"), type = "closed"),
                    linewidth = 0.85, colour = trechos$cor[3]) +
  ggplot2::geom_text(data = trechos, ggplot2::aes(x, y_texto,
                     label = texto, colour = cor), fontface = "bold", size = 3.3) +
  ggplot2::scale_colour_identity() +
  ggplot2::scale_x_continuous(breaks = marcas,
      labels = c("0.05", "0.50", sprintf("%.3f", bordas$x), "2.40"),
      expand = ggplot2::expansion(add = 0.025)) +
  ggplot2::scale_y_continuous(limits = c(-10, 21), breaks = seq(-10, 20, 5),
                              expand = ggplot2::expansion(0)) +
  ggplot2::labs(x = expression(paste("Mean value of alignment to Washington (", mu, ")")),
                y = "US share change (pp)") +
  ggplot2::theme_classic(base_size = 10.5, base_family = "sans") +
  ggplot2::theme(panel.grid.major.y = ggplot2::element_line(colour = "#DBE1E4", linewidth = 0.3),
                 axis.text = ggplot2::element_text(colour = "#293942", size = 8.6),
                 axis.title.x = ggplot2::element_text(margin = ggplot2::margin(t = 6)),
                 axis.title.y = ggplot2::element_text(margin = ggplot2::margin(r = 6)),
                 plot.margin = ggplot2::margin(5, 10, 4, 6))
ggplot2::ggsave("figures/ia_mu.pdf", grafico, width = 6.24, height = 2.95,
                units = "in", device = grDevices::pdf, useDingbats = FALSE)
