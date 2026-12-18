# Execute da raiz após python3 -B model/ia_duas_artigo.py.
# Figuras descritivas. Todas as soluções e os extremos vêm do cálculo em Python.
curves <- read.csv("figures/ia_duas_curvas.csv", stringsAsFactors = FALSE)
cases <- read.csv("figures/ia_duas_reacao.csv", stringsAsFactors = FALSE)
stopifnot(identical(names(curves), c("regime","n","mu")),
          identical(names(cases), c("rule","share","risk","alignment")),
          !anyNA(curves), !anyNA(cases), !anyDuplicated(curves[1:2]),
          identical(cases$rule, c("Closed","Prior","Discretion")),
          all(table(curves$regime) == 402), setequal(curves$regime, c("F","O")),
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
  text(pos, 3.72, c("US share","Cutoff risk","Alignment"), adj=0, font=2)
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

roots_figure <- function(dat) {
  pdf("figures/ia_duas_curvas.pdf", width=7, height=3.28,
      pointsize=11, useDingbats=FALSE, family="Helvetica")
  on.exit(dev.off())
  par(mfrow=c(1,2), mar=c(3.45,3.6,1.95,.85), mgp=c(2.25,.5,0),
      xaxs="i", yaxs="i", las=1, tcl=-.18, col.axis=grey, col.lab=ink, fg=ink)
  for (j in c("F","O")) {
    z <- dat[dat$regime == j, ]
    left <- j=="F"
    ref <- if(left) .62 else .70
    hue <- if(left) ink else teal
    ticks <- if(left) seq(.60,.62,.005) else seq(.690,.705,.005)
    xr <- if(left) c(19.45,27.55) else c(10.15,21.95)
    yr <- if(left) c(.598,.623) else c(.686,.708)
    X <- 100*z$n
    Y <- z$mu
    stopifnot(all(diff(X)>0), min(X)>xr[1], max(X)<xr[2],
              min(Y)>yr[1], max(Y)<yr[2], sum(diff(sign(Y-ref)) != 0)==1)
    plot(X, Y, type="n", axes=FALSE, xlim=xr, ylim=yr,
         xlab="Initial US share (%)", ylab="")
    axis(1, if(left) seq(20,27,2) else seq(11,21,2), lwd=0, lwd.ticks=1)
    axis(2,ticks,sprintf("%.3f",ticks),lwd=0,lwd.ticks=1,cex.axis=.9)
    abline(h=ticks,col=rule,lwd=.75)
    mtext(if(left) "A   Closed weights" else "B   Open weights", side=3,
          line=.55,adj=0,col=ink,font=2)
    lines(X,Y,col=hue,lwd=2.3)
    # Endpoint equilibria at r and B are vertical rays, clipped to the panel.
    segments(X[1],Y[1],X[1],yr[2],col=hue,lwd=2.3)
    segments(tail(X,1),tail(Y,1),tail(X,1),yr[1],col=hue,lwd=2.3)
    abline(h=ref,col=rust,lwd=1.3,lty=2)
    k <- which(diff(sign(Y-ref))!=0)
    # Interpolation locates a marker only. The paper reports isolated roots.
    cross <- approx(Y[k:(k+1)],X[k:(k+1)],xout=ref)$y
    hits <- c(X[1][ref>=Y[1]],cross,tail(X,1)[ref<=tail(Y,1)])
    stopifnot(length(hits)==if(left) 1L else 3L)
    points(hits,rep(ref,length(hits)),pch=21,bg=rust,col="white",lwd=1.2,cex=1.2)
    label <- if(left) "One equilibrium" else "Three equilibria"
    text(if(left) 20 else 14, yr[1]+.15*diff(yr), label, col=rust, adj=0, cex=.85, font=2)
  }
}
reaction_figure(cases)
roots_figure(curves)
