# Rscript --vanilla model/ia_efeitos_mapas.R
source("model/ia_efeitos.R",encoding="UTF-8")
dir.create("output",showWarnings=FALSE)
bs <- round(seq(.415,.795,by=.0025),6)
ms <- round(seq(.35,.85,by=.001),6)
design <- CJ(e=c(.025,.05,.10),B=bs)
design[, ':='(id=1000L+.I,h=.38,c=.4,b=1)]
run_map <- function(i) pair(design[i],.03,ms)
maps <- rbindlist(lapply(seq_len(nrow(design)),run_map))
maps[design,on="id",':='(B=i.B,e=i.e)]
stopifnot(!anyDuplicated(maps,by=c("e","B","mu")),nrow(maps)==length(bs)*length(ms)*3L)
stopifnot(all(maps[unique_pair==TRUE,abs(d_align-(AO-AF)*100)<1e-8]))
# Duração das faixas em μ, sem preencher células com mais de uma raiz.
bands <- function(x) {
  out <- copy(x)
  out[,group:=rleid(rootsF,rootsO,publish)]
  out[,.(lo=min(mu),hi=max(mu),N=.N,rootsF=first(rootsF),rootsO=first(rootsO),publish=first(publish)),by=group]
}
fwrite(maps,paste0(base,"_mapas.csv.gz"))
fwrite(design,paste0(base,"_desenho.csv"))
edges_map <- rbindlist(lapply(unique(design$e),function(ee) {
  a <- maps[e==ee]
  rbindlist(list(extrema(a)[,sample:="all"],
                 if(any(a$publish,na.rm=TRUE)) extrema(a[publish==TRUE])[,sample:="publish"]),fill=TRUE)
}))
edges_map <- merge(edges_map,design[,.(id,B,e)],by="id")
edges_map[,scenario:=id]
fwrite(edges_map,paste0(base,"_extremos_mapas.csv"))
stopifnot(!anyNA(edges_map$id))
snap <- maps[e==.05 & B %in% c(.47,.65) & mu %in% c(.52,.535,.54,.55,.575,.59,.65),
 .(B,mu,rootsF,rootsO,d_exig,d_align,d_cut,d_share,d_tasks,d_gross,publish)]
ranges <- maps[,.(cells=.N,unique_pairs=sum(unique_pair),publish=sum(publish,na.rm=TRUE),
                   max_res=max(c(residualF,residualO),na.rm=TRUE)),by=e]
sub <- fine[publish==TRUE]
focus <- function(x) x[,.(mu,exigF,exigO,AF,AO,qF,qO,nF,nO,d_exig,d_align,d_cut,d_share,d_tasks,d_gross,publish)]
lines <- c("# Mapas com melhora chinesa equivalente a três pontos de mercado", "",
 "Base potencial americana B de 41,5% a 79,5% em passos de 0,25 ponto. Média eleitoral de 0,35 a 0,85 em passos de 0,001. Três meias larguras eleitorais e. h=0,38, c=0,40 e Z uniforme unitário. Redução de 3 pp na base potencial, mantida em todas as comparações.",
 "Em sample=all comparam-se todos os pares com adoção única. Em publish apenas os que justificam a abertura com C/v=0,20. A amostragem da grade não representa frequência empírica.",
 "", "## Cobertura", "",paste("   ",md(ranges)),
 "", "## Extremos observados na grade", "",paste("   ",md(dcast(edges_map,e+sample+metric~edge,value.var="value"))),
 "", "## Pontos de comparação", "",paste("   ",md(snap)),
 "", "## Faixas da referência no corte fino", "",paste("   ",md(bands(fine))),
 "", "## Extremos para a China disposta a abrir no corte fino", "",paste("   ",md(extrema(sub))),
 "", "## Exemplos da referência", "",paste("   ",md(focus(fine[mu %in% c(.52,.5345,.5348,.5356,.54,.55)]))),
 "", "## Parâmetros dos extremos nos mapas", "",paste("   ",md(edges_map[,.(e,sample,metric,edge,value,B,mu,publish)])))
writeLines(lines,paste0(base,"_mapas.md"))
# Matrizes para o painel offline. A unidade de cada probabilidade é %.
# Ordem das colunas no arquivo por célula: n, exigência, alinhamento, risco (F e O),
# variações das tarefas e do índice bruto, decisão e números de raízes.
pack <- function(tab) {
  x <- tab[,.(nF=100*nF,nO=100*nO,pF=100*exigF,pO=100*exigO,
             aF=100*AF,aO=100*AO,qF=100*qF,qO=100*qO,d_tasks,d_gross,
             choice=as.numeric(publish),rootsF,rootsO)]
  jsonlite::toJSON(as.matrix(x),digits=6,na="null",matrix="rowmajor")
}
setorder(maps,e,B,mu)
payload <- paste0('{"maps":',pack(maps),',"fine":',pack(fine),'}')
writeLines(payload,"output/ia_efeitos_dados.json")
