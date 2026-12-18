# A partir da raiz do projeto ou do ZIP. Fonte: apêndices A.1–A.7.
source("model/verificar_ia_reacao_indispensavel.R", encoding="UTF-8")
library(ggplot2)
dir.create("figures", showWarnings=FALSE)
perdas <- seq(.25,.36,length.out=221)
curvas <- data.frame(perda=perdas, otima=.56, fixo=.56-qF*perdas,
                     mantida=vapply(perdas,function(z) raiz(.56,z),numeric(1)))
stopifnot(!anyNA(curvas),!anyDuplicated(curvas$perda),all(diff(perdas)>0),
          all(diff(curvas$mantida)<0),all(diff(curvas$fixo)<0),
          all(curvas$mantida>=.56-perdas),all(curvas$mantida<=.56),
          all(curvas$fixo>=.56-perdas),all(curvas$fixo<=.56))
igual(res(curvas$mantida,.56,perdas),0)
igual(tail(curvas$mantida,1),minimo["exig"])
igual(tail(curvas$fixo,1),minimo["fixo"])
# Limiar de igualdade com a participação inicial em cada contrafactual.
lim_exig <- uniroot(function(z) res(nF,.56,z),c(.25,.36),tol=1e-14)$root
lim_fixo <- (.56-nF)/qF
stopifnot(.25<lim_exig,lim_exig<lim_fixo,lim_fixo<.36,
          1-2*.36*.25/c_a>0, c_a/.36>2*.8^3)
igual(raiz(.56,lim_exig),nF)
igual(.56-qF*lim_fixo,nF)
cor1 <- "#00665E"
cor2 <- "#A03F1A"
cor3 <- "#374E80"
cinza <- "#40454A"
g <- ggplot(curvas,aes(x=perda)) +
  annotate("rect",xmin=lim_exig,xmax=.36,ymin=.35,ymax=.585,fill="#F7EBDE") +
  geom_hline(yintercept=c(.36,.44,.48,.52,.56),colour="#D6DBDB",linewidth=.27) +
  geom_hline(yintercept=nF,colour=cinza,linewidth=.43,linetype="dotted") +
  geom_line(aes(y=otima),colour=cor1,linewidth=1.05) +
  geom_line(aes(y=fixo),colour=cor3,linewidth=.75,linetype="longdash") +
  geom_line(aes(y=mantida),colour=cor2,linewidth=.9) +
  annotate("point",x=lim_exig,y=nF,colour=cor2,size=2.2) +
  annotate("point",x=lim_fixo,y=nF,shape=21,fill="white",colour=cor3,size=2,stroke=.85) +
  annotate("text",x=.251,y=.573,label="Washington optimizes (56%)",colour=cor1,hjust=0,size=3.35,fontface="bold") +
  annotate("text",x=.251,y=.462,label="Cutoff risk fixed at 45.6%",colour=cor3,hjust=0,size=3.15) +
  annotate("text",x=.251,y=.386,label="Closed weights (40%)",colour=cinza,hjust=0,size=3.1) +
  annotate("text",x=.309,y=.363,label="Certification maintained",colour=cor2,hjust=1,size=3.2) +
  annotate("segment",x=.310,y=.364,xend=.327,yend=raiz(.56,.327)-.002,colour=cor2,linewidth=.38) +
  annotate("text",x=(lim_exig+.36)/2,y=.498,label="Expansion requires\ndropping certification",lineheight=1.05,
           colour="#71381B",size=3.1) +
  scale_y_continuous(limits=c(.35,.585),breaks=seq(.36,.56,.04),
                     labels=function(z) paste0(round(100*z),"%"),expand=c(0,0)) +
  scale_x_continuous(limits=c(.25,.36),breaks=c(.25,.27,.29,.31,.33,.35,.36),
                     labels=function(z) sprintf("%.2f",z),expand=c(0,0)) +
  labs(x="Loss per American customer if service stops (model units)",
       y="US share of all buyers") +
  theme_classic(base_size=10.5,base_family="sans") +
  theme(axis.line=element_line(linewidth=.35,colour=cinza),
        axis.ticks=element_line(linewidth=.3),axis.text=element_text(colour=cinza),
        axis.title.x=element_text(margin=margin(t=6)),axis.title.y=element_text(margin=margin(r=6)),
        plot.margin=margin(4,12,3,4))
ggsave("figures/ia_reacao.pdf",plot=g,width=6.22,height=3.12,units="in",
       device=grDevices::pdf,useDingbats=FALSE)
write.csv(curvas,"figures/ia_reacao.csv",row.names=FALSE)
cat("\n## Figura 2\n\n",sprintf("221 pontos no intervalo fechado [0,25; 0,36]. Fronteira com exigência mantida = %.9f. Fronteira a risco fixo = %.9f.",lim_exig,lim_fixo),
    "\n\n",sprintf("Participação se a exigência continuar no início e no fim = %.9f e %.9f.",curvas$mantida[1],tail(curvas$mantida,1)),
    "\n\n",sprintf("Versão de ggplot2 %s.",as.character(packageVersion("ggplot2"))),"\n",
    file=destino,append=TRUE,sep="")
