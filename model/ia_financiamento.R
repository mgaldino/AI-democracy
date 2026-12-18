# LC_ALL=en_US.UTF-8 Rscript --vanilla model/ia_financiamento.R
library(data.table)
library(ggplot2)
library(patchwork)
base <- "quality_reports/2026-12-18_ia_efeitos"
allm <- fread(paste0(base,"_mapas.csv.gz"))
f <- fread(paste0(base,"_corte.csv"))
z <- fread(paste0(base,"_grade.csv.gz"))
stopifnot(!anyDuplicated(allm,by=c("B","mu","e")), !anyDuplicated(f,by="mu"))
tol <- 1e-8
x <- allm[unique_pair==TRUE & e==.05]
x[, gain := -d_align]
stopifnot(nrow(x)==73000, sum(x$publish)==237,all((x$gain>20+tol)==x$publish),
          all(abs(x$gain-100*(x$AF-x$AO))<tol),all(x$d==.03))
x[,group:=fcase(exigF<tol & exigO<tol,"1. Nunca exige",
                 exigF>1-tol & exigO>1-tol,"2. Sempre exige",
                 exigF>exigO+tol,"3. Exige menos",
                 exigF+tol<exigO,"4. Exige mais",default="5. Mesma frequência parcial")]
decomp <- x[,.(casos=.N, pior=min(gain),melhor=max(gain),favor=sum(gain>tol),
               paga=sum(publish),aFmedio=mean(AF)),by=group][order(group)]
x[,part:=fcase(gain< -tol,"1. Piora",abs(gain)<=tol,"2. Igual",gain<=20+tol,"3. Melhora insuficiente",default="4. Financia")]
parts <- x[,.(N=.N,pct=100*.N/nrow(x)),by=part][order(part)]
same <- x[group=="2. Sempre exige"]
slopes <- x[,.(maxa=max(aF),maxdiff=max(100*(aF-aO)),maxAF=max(AF),possible=sum(AF>.2+tol),
               low=sum(AF<=.2+tol),fall=sum(gain>tol),maxB=max(B[publish]),minB=min(B[publish]),
               minMu=min(mu[publish]),maxMu=max(mu[publish]),
               minDrop=min(-d_exig[publish]),largestSame=max(same$gain))]
tau <- c(0,.5,1,2,2.5,3,4,5,10,15,20,25,30,35,40)
sensitivity <- function(g) {
  v <- vapply(tau,function(t)sum(g>t+tol),numeric(1))
  data.table(threshold=tau,n=v,pct=100*v/length(g))
}
sens <- sensitivity(x$gain)
sens_all <- allm[unique_pair==TRUE,sensitivity(-d_align),by=e]
byd <- z[unique_pair==TRUE & id==1 & d %in% c(.01,.02,.03,.04,.05,.06,.07,.08,.085),
  .(pairs=.N, gain=sum(d_align< -tol), financed=sum(publish),min_gain=min(-d_align),max_gain=max(-d_align)),by=d]
local <- x[,.(pairs=.N,positive=sum(gain>tol),pays=sum(publish),best=max(gain),worst=min(gain)),by=B][order(B)]
fine <- f[unique_pair==TRUE]
cases <- fine[mu %in% c(.52,.53,.5345,.5348,.5356,.54,.55,.60,.65),
          .(mu,exigF,exigO,AF,AO,avoided=-d_align,net=.6*(AF-AO)-.12)]
# Heterogeneidade mundial somente em mu. Peso v=0,60 para cada país, custo total 0,12.
port <- function(v) {
  r <- fine[match(v,mu)]
  stopifnot(!anyNA(r$mu),!anyDuplicated(v))
  data.table(mu=paste(v,collapse=" / "),countries=length(v),best=max(-r$d_align),
             total=sum(-r$d_align),net=.60*sum(r$AF-r$AO)-.12)
}
world <- rbindlist(list(port(c(.53)),port(c(.53,.55)),port(c(.55,.56,.57,.58,.59,.60,.61,.62)),
                         port(c(.55,.56,.57,.58,.59,.60,.61,.62,.63)),port(c(.5348))))
block <- function(x) paste("   ",capture.output(print(as.data.frame(x),row.names=FALSE,digits=7)))
out <- c("# Por que um parceiro raramente paga a abertura mundial?", "",
 "A grade de referência usa e=0,05, d=0,03, h=0,38, c=0,40 e Z uniforme unitário. O numerador é o número de pares com ganho de alinhamento evitado acima do custo relativo. O denominador inclui apenas adoção única em cada regime. Níveis em frações. Ganhos em pontos percentuais. Tolerância 1e−8 pp.",
 "", "## Reação de Washington", "",block(decomp),"",block(slopes),"",block(parts),
 "", "## Quantos parceiros isolados pagariam? Limiar C/v em pontos", "",block(sens),
 "", "## Mesma conta por meia largura eleitoral", "",block(sens_all),
 "", "## Grade separada de desconto d, com B fixo em 0,47 e passo de μ 0,005", "",block(byd),
 "", "## Pontos de referência com B = 0,47", "",block(cases),
 "", "## Publicação mundial paga uma vez. Exemplos com países distintos", "",
 "Mantêm-se B=0,47, d=0,03, os demais parâmetros acima e o benefício de 0,60 por parceiro. Só μ varia. O total soma pontos de alinhamento evitados, não é probabilidade. Se C crescer proporcionalmente ao número de mercados, vale comparar a média com 20 pp.", "",block(world),
 "", "## Por B, extremos e contagens", "",block(local))
writeLines(out,"quality_reports/2026-12-18_ia_financiamento.md")
fwrite(sens,"quality_reports/2026-12-18_ia_financiamento.csv")
ink <- "#143248"; teal <- "#00665C"; clay <- "#A9451C"
th <- theme_minimal(base_size=12,base_family="Helvetica")+
 theme(text=element_text(colour=ink),plot.title=element_text(face="bold",size=14),
       plot.subtitle=element_text(size=11,margin=margin(b=12)),panel.grid.minor=element_blank(),
       axis.title=element_text(size=11),panel.grid.major.x=element_blank(),plot.margin=margin(12,16,7,6))
curve <- data.table(t=seq(0,40,.1))
curve[,pct:=100*(1-findInterval(t+tol,sort(x$gain))/nrow(x))]
pt <- sens[threshold %in% c(0,5,20)]
pt[,lab:=paste0(formatC(pct,digits=2,format="f",decimal.mark=","),"%")]
p1 <- ggplot(curve,aes(t,pct))+geom_line(linewidth=1.1,colour=teal)+
 geom_point(data=pt,aes(threshold,pct),colour=clay,size=3)+
 geom_text(data=pt,aes(threshold,pct,label=lab),hjust=0,nudge_x=.65,nudge_y=1.4,colour=clay,fontface="bold",size=4)+
 scale_x_continuous(breaks=c(0,5,10,20,30,40))+
 scale_y_continuous(expand=expansion(mult=c(.03,.19)),labels=function(a)paste0(a,"%"))+
 labs(title="1   Quanto custa abrir?",subtitle="Parcela das 73 mil combinações em que o ganho\nde um único parceiro supera a despesa mundial.",
      x="Queda mínima de alinhamento exigida (p.p.)",y=NULL)+th
k <- data.table(N=1:12)
g <- cases[mu==.55,avoided]
g12 <- fine[mu %in% (seq(55,66)/100), -d_align]
stopifnot(length(g)==1L, length(g12)==12L, max(abs(g12-g))<tol)
k[,benefit:=N*g]
p2 <- ggplot(k,aes(N,benefit))+geom_col(aes(fill=benefit>20),width=.78)+
 scale_fill_manual(values=c("FALSE"="#B9C9D1","TRUE"=teal),guide="none")+
 geom_hline(yintercept=20,colour=clay,linewidth=.8,linetype=2)+
 annotate("text",x=.6,y=21.8,label="Custo mundial",colour=clay,hjust=0,fontface="bold",size=4)+
 scale_x_continuous(breaks=c(1,3,6,8,9,12))+scale_y_continuous(breaks=seq(0,30,5))+
 labs(title="2   Quantos parceiros se beneficiam?",subtitle="Ganho político somado quando cada parceiro reduz\no alinhamento em 2,45 pontos. A China paga uma vez.",
      x="Número de países",y="Soma de pontos de alinhamento evitados")+th
p <- (p1+p2)+plot_annotation(title="Quando vale a pena financiar a abertura chinesa?",
 subtitle="À esquerda, cada célula é uma economia alternativa. À direita, países distintos recebem os mesmos pesos.",
 caption=paste0("Modelo sintético. A sensibilidade varia C/v, mantendo fixos os equilíbrios. O eixo vertical à esquerda mede uma fração da grade, sem interpretação empírica.\n",
 "À direita, B = 0,47 e o valor americano do alinhamento varia de 0,55 a 0,66. Cada país tem peso 0,60. O custo global de 0,12 equivale a 20 pontos somados."),
 theme=theme(text=element_text(family="Helvetica",colour=ink),plot.title=element_text(size=21,face="bold"),
 plot.subtitle=element_text(size=13,margin=margin(t=6,b=14)),plot.caption=element_text(size=10.5,hjust=0,lineheight=1.2,margin=margin(t=12)),
 plot.margin=margin(24,24,18,24),plot.background=element_rect(fill="white",colour=NA)))
dir.create("output/pdf",showWarnings=FALSE,recursive=TRUE)
ggsave("output/pdf/ia_financiamento.pdf",p,width=12.6,height=6.6,device=grDevices::cairo_pdf)
