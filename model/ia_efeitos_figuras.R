# Rscript --vanilla model/ia_efeitos_figuras.R
library(data.table)
library(ggplot2)
library(grid)
library(patchwork)
base <- "quality_reports/2026-12-18_ia_efeitos"
fine <- fread(paste0(base,"_corte.csv"))
maps <- fread(paste0(base,"_mapas.csv.gz"))
grid0 <- fread(paste0(base,"_grade.csv.gz"))
stopifnot(nrow(maps)==229959, nrow(fine)==2301, nrow(grid0)==142186,
          !anyDuplicated(maps,by=c("e","B","mu")))
stopifnot(abs(fine[mu==.5348,d_align]+22.17338)<1e-4)
dir.create("output/pdf",recursive=TRUE,showWarnings=FALSE)
dir.create("output/figures",recursive=TRUE,showWarnings=FALSE)
ink <- "#132F43"; grey <- "#4B6072"; sea <- "#006B65"; gold <- "#A44315"
shade <- "#CDECE8"; gap <- "#A6AFBD"
num <- function(x) format(x,trim=TRUE,decimal.mark=",",scientific=FALSE)
th <- theme_minimal(base_size=12,base_family="Helvetica")+
 theme(text=element_text(colour=ink),plot.background=element_rect(fill="white",colour=NA),
       axis.text=element_text(colour=grey,size=10),axis.title=element_text(size=11),
       panel.grid.minor=element_blank(), panel.grid.major.x=element_blank(),
       panel.grid.major.y=element_line(colour="#DFE6EB",linewidth=.3),
       strip.text=element_text(size=12,face="bold",hjust=0),
       panel.spacing=unit(14,"pt"),plot.margin=margin(6,12,4,6),
       plot.title=element_text(face="bold",size=13,margin=margin(b=5)))
page <- function(p,i,title,sub,foot) {
  p + plot_annotation(title=title,subtitle=sub,caption=foot,
    theme=theme(text=element_text(family="Helvetica",colour=ink),
        plot.title=element_text(size=20,face="bold",margin=margin(b=7)),
        plot.subtitle=element_text(size=12,colour=grey,lineheight=1.2,margin=margin(b=12)),
        plot.caption=element_text(hjust=0,size=10.5,colour=grey,lineheight=1.22,margin=margin(t=12)),
        plot.background=element_rect(fill="white",colour=NA),plot.margin=margin(21,26,19,26)))
}
f <- fine[mu>=.52 & mu<=.55]
f[,grp:=rleid(unique_pair)]
ribbons <- f[,.(left=min(mu)-.00005,right=max(mu)+.00005),by=.(type=rleid(unique_pair,publish),unique_pair,publish)]
point <- f[mu==.5348]
panel <- function(col,lab,at,offset,cl=ink) {
  ggplot(f,aes(x=mu,y=.data[[col]])) +
    geom_rect(data=ribbons[publish==TRUE],aes(xmin=left,xmax=right),ymin=-Inf,ymax=Inf,
              inherit.aes=FALSE,fill=shade)+
    geom_rect(data=ribbons[unique_pair==FALSE],aes(xmin=left,xmax=right),ymin=-Inf,ymax=Inf,
              inherit.aes=FALSE,fill=gap)+
    geom_hline(yintercept=0,colour="#7B8E9B",linewidth=.45)+
    geom_line(data=f[unique_pair==TRUE],aes(group=grp),linewidth=1.15,colour=cl)+
    geom_point(data=point,shape=21,size=3.6,stroke=.9,fill=gold,colour="white")+
    annotate("text",x=.5335,y=point[[col]]+offset,hjust=1,label=at,fontface=2,colour=gold,size=4.3)+
    scale_x_continuous(breaks=c(.52,.53,.54,.55),labels=num,expand=expansion(mult=.03))+
    scale_y_continuous(labels=num,expand=expansion(mult=.12))+
    labs(title=lab,x=NULL,y=NULL)+th
}
p1 <- page(wrap_plots(
  panel("d_exig","Exigência dos EUA  /  p.p.","−57,0",0),
  panel("d_align","Alinhamento do parceiro  /  p.p.","−22,2",0),
  panel("d_cut","Risco de corte  /  p.p.","−19,9",0),
  panel("d_share","Participação americana  /  p.p.","+1,20",0,sea),
  panel("d_tasks","Tarefas automatizadas  /  %","+0,48%",0,sea),
  panel("d_gross","Ganho produtivo bruto  /  %","+0,67%",0,sea),ncol=2),
  1,"1    Uma pequena mudança produtiva pode vir com uma grande mudança política",
  "Efeito de abrir os pesos chineses, aberto menos fechado. No eixo horizontal, o valor médio do alinhamento para Washington (μ).\nVerde-claro indica onde a China decide abrir. Cinza indica equilíbrios múltiplos. O ponto laranja marca μ = 0,5348.",
  "B = 0,47   ·   d = 0,03   ·   h = 0,38   ·   c = 0,40   ·   Z uniforme em [0, 1]   ·   e = 0,05. O recorte amplia a região de transição.\nNas quatro primeiras séries, a unidade é o ponto percentual. As duas últimas usam como base os totais de duas datas com pesos fechados.")
pal <- scale_fill_gradient2(low="#00625F",mid="#FBF8F0",high="#BA431D",
          limits=c(-45,45),midpoint=0,na.value=gap,breaks=c(-40,-20,0,20,40),
          name="Alinhamento, variação em p.p.",guide=guide_colourbar(barwidth=unit(3.5,"in"),barheight=unit(.14,"in")))
heat <- function(z,lab) {
  ggplot(z,aes(x=B,y=mu,fill=d_align))+geom_raster()+
    scale_x_continuous(breaks=c(.45,.55,.65,.75),labels=c("45%","55%","65%","75%"),expand=c(0,0))+
    scale_y_continuous(breaks=seq(.4,.8,.1),labels=num,expand=c(0,0))+
    pal+labs(title=lab,x="Base americana com acesso seguro",y="Valor médio do alinhamento (μ)")+
    th+theme(legend.position="bottom",panel.grid=element_blank())
}
zoom <- heat(maps[e==.05 & B<=.55 & mu>=.49 & mu<=.59],"D   Detalhe da faixa de redução em B")+
  scale_x_continuous(breaks=c(.43,.47,.51,.55),labels=c("43%","47%","51%","55%"),expand=c(0,0))+
  scale_y_continuous(breaks=c(.50,.52,.54,.56,.58),labels=num,expand=c(0,0))
maps4 <- wrap_plots(heat(maps[e==.025],"A   Eleição mais concentrada   /   e = 0,025"),
                   heat(maps[e==.05],"B   Referência   /   e = 0,050"),
                   heat(maps[e==.1],"C   Eleição mais dispersa   /   e = 0,100"),
                   zoom,ncol=2,guides="collect") & theme(legend.position="bottom")
p2 <- page(maps4,2,"2    A abertura pode reduzir ou aumentar o alinhamento",
  "Em verde, o parceiro se alinha menos. Em laranja, mais. Bege indica pouca ou nenhuma mudança. Cinza indica multiplicidade.\nCada célula compara os mesmos parâmetros antes e depois da abertura. A base potencial americana cai 3 pontos em todos os casos.",
  "h = 0,38   ·   c = 0,40   ·   Z uniforme em [0, 1]. Varia-se a meia largura eleitoral e. O painel D amplia uma parte do painel B.\nAs regiões laranja são contrafactuais. Se este mercado sozinho tiver de justificar o custo de abrir, a China não abre nessas regiões.")
# Recorte da grade de d. Cada painel mantém a mesma escala de cores.
dmap <- function(index,title) {
  x <- grid0[id==index & mu>=.4 & mu<=.7]
  ggplot(x,aes(x=100*d,y=mu,fill=d_align))+geom_raster()+
    scale_x_continuous(breaks=seq(0,8,2),expand=c(0,0))+
    scale_y_continuous(breaks=seq(.4,.7,.05),labels=num,expand=c(0,0))+
    pal+labs(title=title,x="Melhora chinesa (d em pontos de mercado)",y="Valor médio do alinhamento (μ)")+
    th+theme(legend.position="bottom",panel.grid=element_blank())
}
third <- wrap_plots(dmap(1,"A   Referência   /   B = 47%, teto de Z = 1"),
  dmap(10,"B   Vantagem americana maior   /   B = 65%"),
  dmap(5,"C   Recuo mais custoso   /   teto de Z = 1,25"),
  dmap(4,"D   Recuo menos custoso   /   teto de Z = 0,8"),
  ncol=2,guides="collect") & theme(legend.position="bottom")
p3 <- page(third,3,"3    Onde a melhora chinesa tem mais efeito político?",
  "Efeito contrafactual no alinhamento. Cada painel altera um parâmetro da referência. O eixo horizontal mede quantos pontos\nde mercado a alternativa chinesa ganharia com acesso americano garantido. As células cinza têm mais de um equilíbrio.",
  "h = 0,38   ·   c = 0,40   ·   e = 0,05. Z é uniforme entre zero e o teto indicado. Resolução de μ de 0,005 e de d de 0,25 ponto.\nAs faixas estreitas são sensíveis à resolução. A extensão das áreas coloridas não mede a frequência dos efeitos no mundo real.")
grDevices::cairo_pdf("output/pdf/ia_efeitos.pdf",width=12.6,height=9.4,onefile=TRUE)
for(p in list(p1,p2,p3)) print(p)
dev.off()
ggsave("output/figures/ia_efeitos.png",plot=p1,device=ragg::agg_png,width=12.6,height=9.4,dpi=155)
