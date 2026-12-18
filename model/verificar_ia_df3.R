# Reproduz a Tabela 2 e as contas de A.9 a partir dos limites da Proposição 2.
# Executar na raiz do projeto após model/figura_ia_mu.R.
limites <- read.csv("figures/ia_mu_limites.csv")
fechado <- subset(limites, abs(perda - 0.50) < 1e-10)
aberto <- subset(limites, abs(perda - 0.25) < 1e-10)
mu <- c(0.35, 1.38)
stopifnot(nrow(fechado) == 1L, nrow(aberto) == 1L,
          mu[1] >= 0.05, mu[1] < fechado$inicio, mu[2] > fechado$fim,
          mu[2] < aberto$inicio, fechado$fim < aberto$inicio)

# A.5, com m = 1, c = 0.5, Z uniforme em [0,1].
alinhamento <- function(n, perda) n * (1 - n) * perda / 0.5
for (j in list(fechado, aberto)) {
  q <- (1 - j$r) * (1 - alinhamento(j$r, j$perda))
  stopifnot(abs(j$r + j$perda * q - j$b) < 1e-10)
}
n_f <- c(fechado$b, fechado$r)
n_c <- c(aberto$b, aberto$r)
n_o <- rep(aberto$b, 2)
com_media <- function(x) c(x, mean(x))
tabela <- data.frame(mercado = c("A", "B", "Mundo"), fechado = com_media(n_f),
                     mantida = com_media(n_c), otima = com_media(n_o))
stopifnot(all(round(100 * as.matrix(tabela[-1]), 2) ==
                cbind(c(62.8, 40, 51.4), c(56, 43.64, 49.82), c(56, 56, 56))),
          all(sign(n_c - n_f) == sign(n_o - n_f)),
          mean(n_c - n_f) < 0, mean(n_o - n_f) > 0)

# Apenas B exige certificação sob F. O custo mundial é pago uma vez.
a_f <- alinhamento(fechado$r, fechado$perda)
a_c <- alinhamento(aberto$r, aberto$perda)
custo <- 1.2 * 0.1
ganho_china <- 0.6 * a_f - custo
bruto_mantida <- 0.6 * (a_f - a_c)
opcao <- mu[2] * a_f - (1 - a_f) * (fechado$r - fechado$r^2 / 2)
ganho_eua <- sum(n_o - n_f) - opcao
lucro <- sum(n_o - n_f) + fechado$r * (1 - a_f) * (1 - fechado$r)
limite <- mu[2] + ganho_eua / a_f
stopifnot(max(abs(c(ganho_china, ganho_eua, lucro) - c(0.024, 0.004, 0.2744))) < 1e-9,
          bruto_mantida < custo, mu[2] < limite, limite < aberto$inicio)
write.csv(tabela, "figures/ia_df3.csv", row.names = FALSE)
dir.create("quality_reports", showWarnings = FALSE)
writeLines(c(
  "# Uma publicação mundial em dois mercados hipotéticos",
  "", "Tabela 2 e A.9. Cada país tem massa unitária de compradores da tarefa.",
  "A participação mundial é a média. Os ganhos dos governos são somas.",
  "", "| Mercado | Fechado | Decisão mantida | Discricionariedade |",
  "|---|---:|---:|---:|",
  sprintf("| %s | %.2f%% | %.2f%% | %.2f%% |", tabela$mercado,
          100 * tabela$fechado, 100 * tabela$mantida, 100 * tabela$otima), "",
  sprintf("Variações mundiais condicionais à publicação em p.p. %.6f e %+.6f.",
          100 * mean(n_c - n_f), 100 * mean(n_o - n_f)), "",
  sprintf("L_F = %.8f, K_F = %.8f, L_O = %.8f.", fechado$inicio, fechado$fim, aberto$inicio),
  sprintf("Com A fixo, os sinais persistem para K_F < mu_B < %.8f.", limite), "",
  sprintf("Valor perdido por Washington em B = %.6f. Ganho total = %.6f.", opcao, ganho_eua),
  sprintf("Ganho das firmas dos EUA = %.6f. Ganho líquido de Pequim = %.6f.", lucro, ganho_china),
  sprintf("Decisão mantida em B implica a = %.8f e benefício chinês bruto %.8f < custo %.2f.",
          a_c, bruto_mantida, custo),
  "Nesse caso Pequim reteria os pesos e a participação mundial seria 51,40%."
), "quality_reports/2026-12-18_ia_df3_contas.md")
