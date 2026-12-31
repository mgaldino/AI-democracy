# Execute da raiz após python3 -B model/ia_duas_artigo.py.
# Figuras descritivas. Todas as soluções e os extremos vêm do cálculo em Python.
curves <- read.csv("figures/ia_duas_curvas.csv", stringsAsFactors = FALSE)
cases <- read.csv("figures/ia_duas_reacao.csv", stringsAsFactors = FALSE)
limits <- read.csv("figures/ia_duas_limiares.csv", stringsAsFactors = FALSE)
stopifnot(identical(names(curves), c("regime","n","mu")),
          identical(names(cases), c("rule","share","risk","alignment")),
          !anyNA(curves), !anyNA(cases[c("rule","share","risk")]),
          !anyDuplicated(curves[1:2]),
          identical(cases$rule, c("Closed","FixedRisk","Prior","Discretion")),
          identical(is.na(cases$alignment), c(FALSE,TRUE,FALSE,FALSE)),
          all(table(curves$regime) == 402), setequal(curves$regime, c("C","O")),
          all(vapply(c(curves[-1], cases[c("share","risk")]), function(x)
            is.numeric(x) && all(is.finite(x) & x >= 0 & x <= 1), logical(1))),
          identical(names(limits), c("panel","regime","n","threshold","band_low",
                                     "band_high","closed_share","open_share")),
          !anyNA(limits), setequal(limits$panel, c("A","B")),
          setequal(limits$regime, c("C","O")),
          all(vapply(limits[-(1:2)], function(x)
            is.numeric(x) && all(is.finite(x)), logical(1))))
ink <- "#172D40"
grey <- "#536575"
teal <- "#00776E"
rust <- "#B04B27"
rule <- "#D4DFE1"

reaction_figure <- function(x) {
  pdf("figures/ia_duas_reacao.pdf", width=7, height=1.9, pointsize=11,
      useDingbats=FALSE, family="Helvetica")
  on.exit(dev.off())
  par(mar=rep(0,4), xaxs="i", yaxs="i", fg=ink, col=ink)
  plot.new()
  plot.window(c(0,100), c(0,5.2))
  right <- c(60,79,98)
  text(right, 4.72, c("US share (%)","Cutoff risk (%)","Alignment"), adj=1, font=2)
  text(1, 4.72, "Access and rule", adj=0, font=2)
  segments(1, 4.27, 99, 4.27, col=rule)
  labels <- c("Closed weights", "Open, risk held at closed level (benchmark)",
              "Open, demands fixed by either imposed rule", "Open, discretion")
  tones <- c(ink, grey, rust, teal)
  for (i in 1:4) {
    y <- 4.55 - i
    text(1, y, labels[i], adj=0, col=tones[i])
    values <- c(sprintf("%.2f%%", 100*x$share[i]), sprintf("%.2f%%", 100*x$risk[i]),
                if (is.na(x$alignment[i])) "-" else sprintf("%.3f", x$alignment[i]))
    text(right, y, values, adj=1, col=tones[i])
  }
  segments(1,.12,99,.12,col=rule)
}

# Thresholds for a demand. The band holds the values of alignment that the
# election can produce. A curve below the band: every administration demands.
thresholds_figure <- function(dat) {
  pdf("figures/ia_duas_limiares.pdf", width=7, height=3.2,
      pointsize=11, useDingbats=FALSE, family="Helvetica")
  on.exit(dev.off())
  par(mfrow=c(1,2), mar=c(3.35,4.2,1.95,.6), mgp=c(2.15,.5,0),
      xaxs="i", yaxs="i", las=1, tcl=-.18, col.axis=grey, col.lab=ink, fg=ink)
  for (p in c("A","B")) {
    z <- dat[dat$panel == p, ]
    X <- 100*z$n
    xr <- range(X) + c(-.04,.04)*diff(range(X))
    yr <- range(c(z$threshold, z$band_low, z$band_high)) + c(-.03,.03)
    plot(X, z$threshold, type="n", xlim=xr, ylim=yr, axes=FALSE,
         xlab="Initial US share (%)", ylab="")
    axis(1, lwd=0, lwd.ticks=1)
    axis(2, lwd=0, lwd.ticks=1, cex.axis=.9)
    mtext(expression("Value of alignment" ~ beta), side=2, line=2.9, las=0,
          col=ink, cex=.92)
    rect(xr[1], z$band_low[1], xr[2], z$band_high[1], col="#E3ECEE", border=NA)
    mtext(if (p == "A") "A   Shift of the curve" else "B   Movement along the curves",
          side=3, line=.55, adj=0, col=ink, font=2)
    marks <- 100*c(z$closed_share[1], z$open_share[1])
    abline(v=marks, col=grey, lty=3)
    # One label on each side, so that neighbouring shares do not overlap.
    pad <- .012*diff(xr)
    text(marks[1] - pad, yr[1] + .03*diff(yr), sprintf("%.2f%%", marks[1]),
         col=grey, cex=.78, adj=c(1,0))
    text(marks[2] + pad, yr[1] + .03*diff(yr), sprintf("%.2f%%", marks[2]),
         col=grey, cex=.78, adj=c(0,0))
    for (j in c("C","O")) {
      w <- z[z$regime == j, ]
      lines(100*w$n, w$threshold, col=if (j == "C") ink else teal, lwd=2,
            lty=if (j == "C") 1 else 5)
      at <- w$threshold[abs(100*w$n - marks[1]) < 1e-6]
      if (length(at) == 1) points(marks[1], at, pch=16,
                                  col=if (j == "C") ink else teal)
      at <- w$threshold[abs(100*w$n - marks[2]) < 1e-6]
      if (length(at) == 1) points(marks[2], at, pch=16,
                                  col=if (j == "C") ink else teal)
    }
    text(xr[1] + .02*diff(xr), z$band_low[1] + .06*(z$band_high[1]-z$band_low[1]),
         "Electoral band", col=grey, cex=.8, adj=c(0,0))
    legend("topleft", c(expression(T[C]), expression(T[O])), col=c(ink,teal),
           lty=c(1,5), lwd=2, bty="n", cex=.9)
  }
}

# A magnified view of the same polyline and reference level as panel A, placed
# in the empty part of the band with its own vertical scale.
# The dark corner marks the start of the ray, not another equilibrium.
closed_detail <- function(share_pct, valuation, reference, crossing) {
  left <- 21.0
  right <- 27.8
  bottom <- .640
  top <- .686
  scale <- c(.6309, .6315)
  endpoint <- share_pct[1]
  sx <- function(n) left + 2.1 + (right-left-3.1)*(n-endpoint)/(crossing-endpoint)
  # Plotting room: title above, share labels below the dashed line.
  sy <- function(mu) bottom + .012 + (top-bottom-.026)*(mu-scale[1])/diff(scale)
  last <- which(share_pct > crossing + .10)[1]
  stopifnot(is.finite(last), valuation[1] > reference, max(valuation) > valuation[1],
            all(diff(share_pct) > 0), sx(share_pct[last]) < right,
            min(valuation[seq_len(last)]) > scale[1], max(valuation) < scale[2])
  focus <- seq_len(last)
  rect(left, bottom, right, top, col="white", border=rule, lwd=1.1)
  # Vertical scale of the inset.
  marks <- c(.6310, .6314)
  segments(left+1.6, sy(scale[1]), left+1.6, sy(scale[2]), col=grey)
  segments(left+1.5, sy(marks), left+1.6, sy(marks), col=grey)
  text(left+1.42, sy(marks), sprintf("%.4f", marks), col=grey, adj=1, cex=.7)
  segments(left+1.6, sy(reference), right-.15, sy(reference), col=rust, lty=2, lwd=1.2)
  lines(sx(share_pct[focus]), sy(valuation[focus]), col=ink, lwd=1.8)
  segments(sx(endpoint), sy(valuation[1]), sx(endpoint), sy(scale[2]), col=ink, lwd=1.8)
  points(sx(endpoint), sy(valuation[1]), pch=16, col=ink, cex=.65)
  points(sx(crossing), sy(reference), pch=21, col="white", bg=rust, cex=1.1)
  text((left+right)/2, top-.006, expression("Detail near" ~ mu == 0.631),
       col=ink, cex=.8)
  text(sx(c(endpoint,crossing)), bottom+.006,
       sprintf("%.2f%%", c(endpoint,crossing)), col=grey, cex=.72)
}

# Both panels share one vertical scale, so the band of complete deterrence is
# comparable across them. Label positions are in data coordinates.
roots_figure <- function(dat) {
  pdf("figures/ia_duas_curvas.pdf", width=7, height=3.55,
      pointsize=11, useDingbats=FALSE, family="Helvetica")
  on.exit(dev.off())
  par(mfrow=c(1,2), mar=c(3.35,4.2,1.95,.55), mgp=c(2.15,.5,0),
      xaxs="i", yaxs="i", las=1, tcl=-.18, col.axis=grey, col.lab=ink, fg=ink)
  # Complete deterrence with unique shares: max M_C < mu < min M_O.
  band <- c(max(dat$mu[dat$regime == "C"]), min(dat$mu[dat$regime == "O"]))
  yr <- c(.605,.720)
  ticks <- seq(.61,.71,.02)
  stopifnot(band[1] < band[2], .631 < band[1], .708 > band[2])
  for (j in c("C","O")) {
    z <- dat[dat$regime == j, ]
    left <- j=="C"
    ref <- if(left) .631 else .708
    hue <- if(left) ink else teal
    xr <- if(left) c(19.45,28.1) else c(10.15,22.4)
    X <- 100*z$n
    Y <- z$mu
    stopifnot(all(diff(X)>0), min(X)>xr[1], max(X)<xr[2],
              min(Y)>yr[1], max(Y)<yr[2], sum(diff(sign(Y-ref)) != 0)==1)
    plot(X, Y, type="n", axes=FALSE, xlim=xr, ylim=yr,
         xlab="Initial US share (%)", ylab="")
    axis(1, if(left) seq(20,28,2) else seq(11,21,2), lwd=0, lwd.ticks=1)
    axis(2,ticks,sprintf("%.2f",ticks),lwd=0,lwd.ticks=1,cex.axis=.9)
    mtext(expression("Mean valuation" ~ mu), side=2, line=2.9, las=0, col=ink, cex=.92)
    rect(xr[1], band[1], xr[2], band[2], col="#E3ECEE", border=NA)
    mtext(if(left) "A   Closed weights (C)" else "B   Open weights (O)", side=3,
          line=.55,adj=0,col=ink,font=2)
    lines(X,Y,col=hue,lwd=2.3)
    # Endpoint equilibria at n_all and B are vertical rays, clipped to the panel.
    segments(X[1],Y[1],X[1],yr[2],col=hue,lwd=2.3)
    segments(tail(X,1),tail(Y,1),tail(X,1),yr[1],col=hue,lwd=2.3)
    abline(h=ref,col=rust,lwd=1.3,lty=2)
    k <- which(diff(sign(Y-ref))!=0)
    # Interpolation locates a marker only. The paper reports isolated roots.
    cross <- approx(Y[k:(k+1)],X[k:(k+1)],xout=ref)$y
    hits <- c(X[1][ref>=Y[1]],cross,tail(X,1)[ref<=tail(Y,1)])
    stopifnot(length(hits)==if(left) 1L else 3L)
    points(hits,rep(ref,length(hits)),pch=21,bg=rust,col="white",lwd=1.2,cex=1.2)
    if (left) {
      closed_detail(X, Y, ref, cross)
      text(27.9, .6355, expression(mu == 0.631 * ": one equilibrium"),
           col=rust, adj=1, cex=.8)
      text(X[1]+.18, .710, sprintf("%.2f%%", X[1]), col=ink, adj=0, cex=.8)
      text(tail(X,1)+.15, .6078, sprintf("%.0f%%", tail(X,1)), col=ink, adj=0, cex=.8)
      text(24.3, .693, "Complete deterrence, unique shares", col=ink, cex=.8)
    } else {
      text(20.8, .7035, expression(mu == 0.708 * ": three equilibria"),
           col=rust, adj=1, cex=.76)
      text(X[1]+.2, .6957, sprintf("%.2f%%", X[1]), col=teal, adj=0, cex=.8)
      text(tail(X,1)+.18, .690, sprintf("%.0f%%", tail(X,1)), col=teal, adj=0, cex=.8)
      text(15.4, mean(band), "Complete deterrence, unique shares", col=ink, cex=.76)
    }
  }
}
reaction_figure(cases)
thresholds_figure(limits)
roots_figure(curves)
