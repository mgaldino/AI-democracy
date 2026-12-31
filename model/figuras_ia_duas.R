# Execute da raiz após python3 -B model/ia_duas_artigo.py.
# Figuras descritivas. Todas as soluções e os extremos vêm do cálculo em Python.
curves <- read.csv("figures/ia_duas_curvas.csv", stringsAsFactors = FALSE)
cases <- read.csv("figures/ia_duas_reacao.csv", stringsAsFactors = FALSE)
stopifnot(identical(names(curves), c("regime","n","mu")),
          identical(names(cases), c("rule","share","risk","alignment")),
          !anyNA(curves), !anyNA(cases), !anyDuplicated(curves[1:2]),
          identical(cases$rule, c("Closed","Prior","Discretion")),
          all(table(curves$regime) == 402), setequal(curves$regime, c("C","O")),
          all(vapply(c(curves[-1], cases[-1]), function(x)
            is.numeric(x) && all(is.finite(x) & x >= 0 & x <= 1), logical(1))))
ink <- "#172D40"
grey <- "#536575"
teal <- "#00776E"
rust <- "#B04B27"
rule <- "#D4DFE1"

reaction_figure <- function(x) {
  pdf("figures/ia_duas_reacao.pdf", width=7, height=2.1, pointsize=11,
      useDingbats=FALSE, family="Helvetica")
  on.exit(dev.off())
  par(mar=rep(0,4), xaxs="i", yaxs="i", fg=ink, col=ink)
  plot.new()
  plot.window(c(0,100), c(0,4.2))
  pos <- c(30,54,78)
  text(pos, 3.72, c("US share (%)","Cutoff risk (%)","Alignment"), adj=0, font=2)
  text(1, 3.72, "Access and rule", adj=0, font=2)
  segments(1, 3.27, 99, 3.27, col=rule)
  text(1, 3:1 - 0.22, c("Closed","Open, prior rule","Open, discretion"),
       adj=0, col=c(ink,rust,teal))
  for (i in 1:3) {
    y <- 3.78-i
    tone <- c(ink, rust, teal)[i]
    for (k in 1:3) {
      value <- x[[k+1]][i]
      base <- pos[k]
      span <- 10 * value / c(.25,1,.30)[k]
      segments(base, y, base+10, y, col=rule, lwd=1)
      if (span>0) segments(base, y, base+span, y, col=tone, lwd=3, lend="butt")
      points(base+span,y,pch=16,col=tone,cex=.88)
      label <- if (k==3) sprintf("%.3f",value) else sprintf("%.2f%%",100*value)
      text(base+21, y, label, adj=1, cex=.94)
    }
  }
  segments(1,.23,99,.23,col=rule)
}

# A magnified view of the same polyline and reference level as panel A.
# The dark corner marks the start of the ray, not another equilibrium.
closed_detail <- function(share_pct, valuation, reference, crossing) {
  left <- 19.56
  right <- 24.77
  bottom <- .611
  top <- .6215
  endpoint <- share_pct[1]
  # Keep the two relevant shares at 15% and 85% of the inset width.
  sx <- function(n) left + (right-left)*(.15 + .70*(n-endpoint)/(crossing-endpoint))
  sy <- function(mu) bottom + (top-bottom)*(.31 + .42*(mu-reference)/(max(valuation)-reference))
  last <- which(share_pct > crossing + .10)[1]
  stopifnot(is.finite(last), valuation[1] > reference, max(valuation) > valuation[1],
            all(diff(share_pct) > 0), sx(share_pct[last]) < right,
            sy(valuation[last]) > bottom, min(valuation[share_pct <= right]) > top)
  focus <- seq_len(last)
  rect(left, bottom, right, top, col="white", border=rule, lwd=1.1)
  segments(left+.10, sy(reference), right-.10, sy(reference), col=rust, lty=2, lwd=1.2)
  lines(sx(share_pct[focus]), sy(valuation[focus]), col=ink, lwd=1.8)
  segments(sx(endpoint), sy(valuation[1]), sx(endpoint), top-.0023, col=ink, lwd=1.8)
  points(sx(endpoint), sy(valuation[1]), pch=16, col=ink, cex=.65)
  points(sx(crossing), sy(reference), pch=21, col="white", bg=rust, cex=1.1)
  text((left+right)/2, top-.0011,
       bquote(mu["C"]^"all" == .(sprintf("%.6f", valuation[1]))), col=ink, cex=.84)
  text(sx(c(endpoint,crossing)), bottom+.00125,
       sprintf("%.2f%%", c(endpoint,crossing)), col=grey, cex=.78)
}

roots_figure <- function(dat) {
  pdf("figures/ia_duas_curvas.pdf", width=7, height=3.60,
      pointsize=11, useDingbats=FALSE, family="Helvetica")
  on.exit(dev.off())
  par(mfrow=c(1,2), mar=c(3.35,4.55,1.95,.55), mgp=c(2.15,.5,0),
      xaxs="i", yaxs="i", las=1, tcl=-.18, col.axis=grey, col.lab=ink, fg=ink)
  for (j in c("C","O")) {
    z <- dat[dat$regime == j, ]
    left <- j=="C"
    ref <- if(left) .631 else .708
    hue <- if(left) ink else teal
    ticks <- if(left) seq(.610,.630,.005) else seq(.700,.715,.005)
    xr <- if(left) c(19.45,27.55) else c(10.15,21.95)
    yr <- if(left) c(.608,.634) else c(.697,.716)
    X <- 100*z$n
    Y <- z$mu
    stopifnot(all(diff(X)>0), min(X)>xr[1], max(X)<xr[2],
              min(Y)>yr[1], max(Y)<yr[2], sum(diff(sign(Y-ref)) != 0)==1)
    plot(X, Y, type="n", axes=FALSE, xlim=xr, ylim=yr,
         xlab="Initial US share (%)", ylab="")
    axis(1, if(left) seq(20,27,2) else seq(11,21,2), lwd=0, lwd.ticks=1)
    axis(2,ticks,sprintf("%.3f",ticks),lwd=0,lwd.ticks=1,cex.axis=.9)
    mtext(expression("Mean valuation" ~ mu), side=2, line=3, las=0, col=ink, cex=.92)
    abline(h=ticks,col=rule,lwd=.75)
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
    text(if(left) 26.98 else 19, ref + (if(left) .065 else -.068)*diff(yr),
         bquote(mu == .(sprintf("%.3f", ref))), col=rust, adj=1, cex=.93)
    if (left) closed_detail(X, Y, ref, cross)
    label <- if(left) "One equilibrium" else "Three equilibria"
    text(if(left) 20 else 14, yr[1]+.040*diff(yr), label, col=rust, adj=0, cex=.87, font=2)
  }
}
reaction_figure(cases)
roots_figure(curves)
