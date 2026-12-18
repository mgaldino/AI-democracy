# Rscript --vanilla model/ia_efeitos.R
# Unidades: probabilidades em níveis, variações O-F em pontos percentuais.
library(data.table)
dir.create("quality_reports", showWarnings = FALSE)
base <- "quality_reports/2026-12-18_ia_efeitos"
scenarios <- data.table(
  id = 1:12,
  label = c("Referência", "Eleição mais concentrada", "Eleição mais dispersa",
            "Z até 0,8", "Z até 1,25", "Experiência menor", "Experiência intermediária",
            "Alinhamento menos custoso", "Alinhamento mais custoso",
            "Vantagem inicial maior", "Primeiro exemplo", "Desconto amplo"),
  B = c(rep(.47, 9), .65, .27, .47),
  h = c(rep(.38, 5), .16, .27, .38, .38, .38, .16, .16),
  c = c(rep(.4, 7), .3, .5, .4, .22, .4),
  b = c(1,1,1,.8,1.25,rep(1,7)),
  e = c(.05, .025, .10, rep(.05,9)),
  dmax = c(rep(.085,11), .30))
mus <- round(seq(.1, 1.5, by=.005), 6)
# Polinômios em n com coeficientes em potências crescentes.
plus <- function(u,v) {
  k <- max(length(u),length(v))
  c(u,numeric(k-length(u)))+c(v,numeric(k-length(v)))
}
mul <- function(u,v) {
  out <- numeric(length(u)+length(v)-1)
  for(i in seq_along(u)) {
    j <- seq_along(v)+i-1
    out[j] <- out[j]+u[i]*v
  }
  out
}
market <- function(B,h,cost,b,e,mu) {
  stopifnot(0<h, h<B, B<1, B<b, e>0, min(mu)>=e-1e-12, cost>0)
  p <- c(1,-1/b)
  D <- c(0,1,-.5/b)
  a <- mul(p,c(0,B+h,-.5))/cost
  f <- plus(1,-a)
  Q <- mul(p,f)
  H <- mul(c(h+B,-1),Q)
  fixed <- polyroot(plus(c(2*B,-2),-H))
  fixed <- Re(fixed[abs(Im(fixed))<1e-7])
  constant <- plus(4*e*mul(c(B,-1),a),mul(H,mul(D,f)))
  slope <- mul(H,a)
  slope <- c(slope,numeric(length(constant)-length(slope)))
  # A região de probabilidade interior satisfaz constant-(mu+e)*slope=0.
  cand <- vapply(mu, function(m) polyroot(constant-(m+e)*slope),
                 complex(length(constant)-1))
  n <- c(rep(c(B,B-h,fixed), times=length(mu)), Re(cand))
  idx <- c(rep(seq_along(mu), each=2+length(fixed)),
           rep(seq_along(mu), each=nrow(cand)))
  valid <- c(rep(TRUE,(2+length(fixed))*length(mu)), abs(Im(cand))<1e-7)
  valid <- valid & n>=B-h-1e-8 & n<=B+1e-8
  n <- pmin(B,pmax(B-h,n[valid]))
  idx <- idx[valid]
  ps <- 1-n/b
  ds <- n*(1-n/(2*b))
  aa <- pmin(1,ps*n*(B+h-n/2)/cost)
  threshold <- ds*(1-aa)/aa
  pi_us <- pmin(1,pmax(0,(mu[idx]+e-threshold)/(2*e)))
  q <- ps*(1-aa)*pi_us
  res <- abs(n-B+h*q/(2-q))
  keep <- which(res<1e-8)
  keep <- keep[order(idx[keep],n[keep])]
  keep <- keep[c(TRUE, diff(idx[keep])!=0 | diff(n[keep])>1e-7)]
  nr <- tabulate(idx[keep],nbins=length(mu))
  stopifnot(all(nr>=1),all(res[keep]<1e-8))
  # Havendo mais de uma raiz, só a contagem permanece na base.
  one <- keep[match(seq_along(mu),idx[keep])]
  one[nr!=1] <- NA_integer_
  out <- data.table(roots=nr, n=n[one], exig=pi_us[one], a=aa[one],
                    A=(pi_us*aa)[one], q=q[one], residual=res[one])
  out[, tasks := 16+(2-q)*(n-n^2/2)]
  out[, gross := tasks+h*(1-q*n)]
  out
}
pair <- function(row, ds, mu) {
  lookup <- function(d) market(row$B-d,row$h,row$c,row$b,row$e,mu)
  closed <- lookup(0)
  setnames(closed,paste0(names(closed),"F"))
  opened <- rbindlist(lapply(ds,lookup))
  setnames(opened,paste0(names(opened),"O"))
  tab <- cbind(data.table(id=row$id,d=rep(ds,each=length(mu)),mu=rep(mu,length(ds))),
               closed[rep(seq_along(mu),length(ds))],opened)
  tab[, unique_pair := rootsF==1L & rootsO==1L]
  tab[, ':='(d_exig=100*(exigO-exigF), d_align=100*(AO-AF),
             d_cut=100*(qO-qF), d_share=100*(nO-nF),
             d_tasks=100*(tasksO/tasksF-1), d_gross=100*(grossO/grossF-1),
             china=.6*(AF-AO)-.12)]
  tab[, publish := fifelse(abs(china)<1e-10,NA,china>0)]
  tab
}
all_cases <- rbindlist(lapply(seq_len(nrow(scenarios)),function(i)
  pair(scenarios[i],round(seq(0,scenarios$dmax[i],by=.0025),6),mus)))
fine <- pair(scenarios[1],.03,round(seq(.45,.68,by=.0001),7))
checks <- rbindlist(list(fine[mu %in% c(.5345,.5348)],all_cases[id==11 & d==.06 & mu==.63]))
stopifnot(nrow(checks)==3, all(checks$unique_pair),
          max(abs(checks$nF-c(.432484458,.428013529,.200143014)))<1e-7,
          max(abs(checks$qF-c(.179708481,.198994393,.607830001)))<1e-7,
          max(abs(checks$AF-c(.201499196,.221733808,.240076649)))<1e-7)
metrics <- c("d_exig","d_align","d_cut","d_share","d_tasks","d_gross")
stopifnot(!anyDuplicated(all_cases,by=c("id","mu","d")),
          all(all_cases[unique_pair==TRUE,nF>0 & nO>0 & qF>=0 & qO>=0 & qF<=1 & qO<=1]),
          all(all_cases[unique_pair==TRUE & d==0,abs(d_align)+abs(d_share)<1e-6]),
          all(is.na(all_cases[unique_pair==FALSE,d_align])),
          !anyNA(all_cases[unique_pair==TRUE,..metrics]))
extrema <- function(x) {
  valid <- x[unique_pair==TRUE]
  ranges <- lapply(metrics,function(m) {
    v <- valid[[m]]
    if(!length(v)) return(NULL)
    k <- c(which.min(v),which.max(v))
    data.table(metric=m,edge=c("min","max"),value=v[k],valid[k,.(id,d,mu,exigF,exigO,AF,AO,qF,qO,nF,nO,publish)])
  })
  rbindlist(ranges)
}
edges <- rbindlist(lapply(scenarios$id,function(i) extrema(all_cases[id==i])[,scenario:=i]))
counts <- all_cases[,.(cells=.N, both_unique=sum(unique_pair), multiple=sum(!unique_pair),
                      published=sum(publish,na.rm=TRUE),ties=sum(unique_pair & is.na(publish)),
                      max_residual=max(c(residualF,residualO),na.rm=TRUE)), by=id]
fwrite(scenarios,paste0(base,"_cenarios.csv"))
fwrite(all_cases,paste0(base,"_grade.csv.gz"))
fwrite(fine,paste0(base,"_corte.csv"))
fwrite(edges,paste0(base,"_extremos.csv"))
md <- function(x) capture.output(print(as.data.frame(x),row.names=FALSE,digits=6))
lines <- c("# Efeito contrafactual de abrir os pesos chineses", "",
 "Resultados sintéticos. Diferenças aberto menos fechado, sem selecionar raízes. As probabilidades e a adoção estão em pontos percentuais nas colunas d_exig, d_align, d_cut e d_share. d_tasks e d_gross são variações percentuais sobre o nível fechado de duas datas. Níveis em frações. O preço relativo muda, a capacidade técnica não. A escolha bilateral é publish. Em casos de empate numérico a escolha fica vazia.",
 "", "Grade de μ de 0,10 a 1,50 em passos de 0,005 e de d de zero até dmax em passos de 0,0025. A grade é um exercício, sem probabilidades atribuídas aos parâmetros. Um corte mais fino usa d=0,03 e μ de 0,45 até 0,68 em passos de 0,0001. Extremos da grade, sem garantia de máximos globais.",
 "", "## Hipóteses e cobertura", "", "    Cenários", paste("   ",md(scenarios)),
 "",paste("   ",md(counts)), "", "## Mínimos e máximos na grade por cenário", "",
 paste("   ",md(dcast(edges,scenario+metric~edge,value.var="value"))),
 "", "## Extremos entre todos os cenários", "",paste("   ",md(extrema(all_cases))),
 "", "## Referência com d = 0,03", "",paste("   ",md(extrema(fine))),
 "",paste("   ",md(fine[mu %in% c(.45,.49,.51,.52,.53,.5345,.5348,.535,.54,.55,.56,.57,.58,.6,.63,.68),
     .(mu,rootsF,rootsO,d_exig,d_align,d_cut,d_share,d_tasks,d_gross,publish)])),
 "", "## Pontos anteriores reproduzidos", "",paste("   ",md(checks)))
writeLines(lines,paste0(base,".md"))
