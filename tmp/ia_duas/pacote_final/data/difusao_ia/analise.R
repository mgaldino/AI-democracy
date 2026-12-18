# Rscript --vanilla analise.R (depois de extrair.sh)
options(scipen=999, warn=1)
stopifnot(all(vapply(c("countrycode","haven","png","jsonlite","sandwich"),requireNamespace,
                     logical(1), quietly=TRUE)))
dir.create("processed",showWarnings=FALSE)
write_out <- function(d, name) write.csv(d, file.path("processed", paste0(name,".csv")),
                                          fileEncoding="UTF-8",row.names=FALSE, na="")
ids <- function(x) strsplit(x," ",fixed=TRUE)[[1]]
# Coordenadas 1-based próximas do centro das manchas. Atribuição conservadora pela
# mediana RGB em 3x3 e distância à legenda. NA não constitui classe inferior.
p <- read.csv("pontos.csv", na.strings=c("","NA"))
stopifnot(!anyDuplicated(p$iso), all(grepl("^[A-Z]{3}$",p$iso)))
readmap <- function(name) png::readPNG(paste0("tmp/",name,".png"))
pix <- function(a,x,y) {
  stopifnot(x>1, x<dim(a)[2], y>1,y<dim(a)[1])
  round(255*apply(a[(y-1):(y+1),(x-1):(x+1),1:3],3,median))
}
leg <- function(a,x,y) t(mapply(function(i,j) pix(a,i,j),x,y))
readband <- function(a, x,y, key) {
  d <- sqrt(rowSums(sweep(key,2,pix(a,x,y))^2))
  if (min(d)>28) return(NA_integer_)
  which.min(d)
}
r <- readmap("rand-000")
m <- readmap("ms")
e <- readmap("ms_euro")
stopifnot(all(dim(r)[1:2]==c(1771,2952)), nrow(m)==1700,nrow(e)==1800)
kr <- leg(r,c(925,1210,1520,1870),rep(1550,4))
km <- leg(m,rep(185,6),c(1442,1423,1403,1384,1365,1346))
stopifnot(nrow(unique(kr))==4,nrow(unique(km))==6)
p$rand <- mapply(function(i,j) readband(r,i,j,kr),p$rx,p$ry)
p$ms <- mapply(function(i,j,k) {
  if(is.na(k)) return(NA_integer_)
  readband(if (k=="e") e else m, i,j,km)
},p$mx,p$my,p$msmap)
write_out(p,"pixels")
p$rand[p$rand==4] <- NA_integer_
# Correções e exclusões após comparação à leitura humana, incluindo países sem ponto.
ed <- read.csv("ajustes.csv",na.strings=c("","NA"))
stopifnot(!anyDuplicated(paste(ed$iso,ed$mapa)), all(ed$mapa %in% c("ms","rand")))
for(i in seq_len(nrow(ed))) {
  a <- ed$mapa[i]
  if(!ed$iso[i] %in% p$iso) {
    p[nrow(p)+1,"iso"] <- ed$iso[i]
  }
  p[[a]][p$iso==ed$iso[i]] <- ed$classe[i]
}
stopifnot(all(na.omit(p$rand)%in%1:3),all(na.omit(p$ms)%in%1:6))
# Figura 3, proporção de pixels vermelhos no trecho colorido de cada barra (340 px).
b <- readmap("rand-001")
stopifnot(ncol(b)==962,nrow(b)==665)
bar <- function(cols) {
  n <- rowSums(b[,cols,1]>.92 & b[,cols,2]<.22 & b[,cols,3]<.22)
  # O painel posterior tem 30 barras visíveis e determina as linhas comuns.
  n
}
past <- bar(123:462)
now <- bar(604:943)
rows <- which(now>10 & seq_along(now)>80 & seq_along(now)<603)
runs <- split(rows,cumsum(c(TRUE,diff(rows)>1)))
stopifnot(length(runs)==30,all(lengths(runs)>=3))
fig3 <- data.frame(iso=ids("CHN BLR HKG RUS YEM ZWE ETH SEN IRQ AZE AGO NAM EGY TUN MNE CIV KGZ NIC UGA RWA ZMB HND DZA KHM BHR MDA NPL GHA SAU TZA"),
  pre_pct=round(sapply(runs,function(k) median(past[k]))/340*100,1),
  post_pct=round(sapply(runs,function(k) median(now[k]))/340*100,1))
stopifnot(all(diff(fig3$post_pct)<=0),all(fig3$post_pct>=fig3$pre_pct))
write_out(fig3,"rand_fig3_aprox")
# Bases externas. O byte 9F de Türkiye é ü em MacRoman. Corrigimos explicitamente abaixo.
cc <- function(x) countrycode::countrycode(x,"country.name","iso3c",warn=FALSE,
  custom_match=c("Congo"="COG","Congo (DRC)"="COD","Congo (Brazzaville)"="COG",
   "Türkiye"="TUR","Cote D'Ivoire"="CIV","Ukraine (with certain exceptions)"="UKR"))
ms <- read.csv("raw/microsoft_2026q2.csv",fileEncoding="CP1252",stringsAsFactors=FALSE)
ms[[1]][ms[[1]]=="T\u0178rkiye"] <- "T\u00fcrkiye"
names(ms) <- c("economy","h1_25","h2_25","q1_26","q2_26")
ms$iso <- cc(ms$economy)
for(k in 2:5) ms[[k]] <- as.numeric(sub("%","",ms[[k]]))
stopifnot(!anyNA(ms$iso),!anyDuplicated(ms$iso),all(as.matrix(ms[,2:5])>=0 & as.matrix(ms[,2:5])<=100,na.rm=TRUE))
write_out(ms,"ms_difusao")
api <- readLines("tmp/lista.txt",encoding="UTF-8")
supported <- cc(api)
stopifnot(length(api)>150,all(c("CHL","BRA","DEU","USA")%in%supported), !any(c("RUS","IRN","CHN")%in%supported))
w <- jsonlite::fromJSON("raw/pib_pc.json")[[2]]
stopifnot(all(w$date=="2023"),all(w$indicator$id=="NY.GDP.PCAP.CD"))
w <- data.frame(iso=w$countryiso3code,gdp=w$value)
u <- as.data.frame(haven::read_dta("raw/ideal.dta"))
u <- u[u$year==2023 & !is.na(u$iso3c) & nzchar(u$iso3c),]
stopifnot(!anyDuplicated(u$iso3c), sum(u$iso3c=="USA")==1)
u <- data.frame(iso=u$iso3c,ip=u$idealpointfp,dist=abs(u$idealpointfp-u$idealpointfp[u$iso3c=="USA"]))
d <- merge(p[,c("iso","rand","ms")],ms,by="iso",all=TRUE)
d <- merge(d,fig3,by="iso",all=TRUE)
w <- w[w$iso%in%d$iso,]
stopifnot(!anyDuplicated(w$iso),all(w$gdp>0,na.rm=TRUE))
d <- merge(merge(d,w,by="iso",all.x=TRUE),u,by="iso",all.x=TRUE)
d$region <- countrycode::countrycode(d$iso,"iso3c","continent",warn=FALSE)
d$api <- d$iso%in%supported
oecd <- ids("AUS AUT BEL CAN CHL COL CRI CZE DNK EST FIN FRA DEU GRC HUN ISL IRL ISR ITA JPN KOR LVA LTU LUX MEX NLD NZL NOR POL PRT SVK SVN ESP SWE CHE TUR GBR USA")
brics <- ids("BRA RUS IND CHN ZAF EGY ETH IRN ARE SAU IDN")
d$grupo <- ifelse(d$iso%in%oecd,"OECD",ifelse(d$iso%in%brics,"BRICS","outros"))
d$base <- !d$iso%in%c("CHN","USA") & complete.cases(d[,c("dist","gdp","region")])
stopifnot(length(oecd)==38,!anyDuplicated(d$iso),sum(d$base)>90)
d$comum <- d$base & complete.cases(d[,c("rand","ms")])
d$z <- (d$dist-mean(d$dist[d$comum]))/sd(d$dist[d$comum])
d$incerto <- d$iso %in% ed$iso
write_out(d,"paises")
# Inclui só países com todos os controles em cada comparação. Cortes de legenda
# evitam imputar pontos médios. Estimativas em pontos percentuais por 1 DP.
models <- list()
groups <- list()
for(source in c("rand","ms")) {
  for(spec in c("simples","renda","continente","acesso","comum","alto","sem_ajustes","sem_europa")) {
    x <- d[d$base & !is.na(d[[source]]),]
    if(spec=="acesso") x <- x[x$api,]
    if(spec=="comum") x <- x[x$comum,]
    if(spec=="sem_ajustes") x <- x[!x$incerto,]
    if(spec=="sem_europa") x <- x[x$region!="Europe",]
    # Sem variação dentro da região, o único país não informa o coeficiente de z
    # e tem alavancagem 1, que inviabiliza HC3. Removê-lo só nas regressões com FE.
    if(!spec %in% c("simples","renda")) {
      freq <- table(x$region)
      x <- x[x$region %in% names(freq)[freq>1],]
    }
    x$y <- 100*as.numeric(x[[source]]>=if(spec=="alto") 3 else 2)
    f <- switch(spec,simples=y~z,renda=y~z+log(gdp),y~z+log(gdp)+factor(region))
    fit <- lm(f,x,na.action=na.fail)
    stopifnot(max(hatvalues(fit))<.9999,!anyNA(coef(fit)))
    se <- sqrt(sandwich::vcovHC(fit,type="HC3")["z","z"])
    beta <- unname(coef(fit)["z"])
    ci <- beta+c(-1,1)*qt(.975,df.residual(fit))*se
    models[[length(models)+1]] <- data.frame(source,spec,n=nrow(x),positivos=sum(x$y>0),
                              beta,se,li=ci[1],ls=ci[2])
    if(spec %in% c("simples","acesso")) for(gr in c("OECD","BRICS","outros")){
      v <- x$y[x$grupo==gr]
      groups[[length(groups)+1]] <- data.frame(source,spec,grupo=gr,n=length(v),acima=sum(v>0),
                                               pct=mean(v))
    }
  }
}
est <- do.call(rbind,models)
grp <- do.call(rbind,groups)
write_out(est,"modelos")
write_out(grp,"grupos")
md <- function(obj) {
  line <- function(x) paste0("| ",paste(x,collapse=" | ")," |")
  c(line(names(obj)),line(rep("---",ncol(obj))),
    apply(format(obj,digits=4,trim=TRUE),1,line))
}
writeLines(c("# Diagnóstico e estimativas exploratórias","",
 "Células positivas são faixas acima da primeira (ou da segunda em alto). HC3, IC de 95%.",
 "","## Cobertura","",sprintf("Dimensões do CSV da Microsoft normalizado: %d x %d. Cruzamento: %d x %d. Comuns elegíveis: %d.",
 nrow(ms),ncol(ms),nrow(d),ncol(d),sum(d$comum)),sprintf("Faixas lidas MS %d, RAND %d. DP de distância diplomática no conjunto comum %.4f.",sum(!is.na(d$ms)),sum(!is.na(d$rand)),sd(d$dist[d$comum])),
 paste("Sem correspondência na lista de acesso (verificar):",paste(d$iso[!d$api],collapse=" ")),
 paste("Nomes da lista sem ISO:",paste(api[is.na(supported)],collapse=", ")),
 paste("Sem ponto ideal:",paste(d$iso[is.na(d$dist)],collapse=" ")),
 paste("Sem PIB:",paste(d$iso[is.na(d$gdp)],collapse=" ")),
 "","## Ausências por variável","",md(data.frame(campo=names(d),NA_n=colSums(is.na(d)))),
 "","## Dispersão","", "~~~",capture.output(summary(d[,c("dist","gdp","ms","rand","h2_25")])), "~~~",
 "","## Diferenças entre grupos","",md(grp),"","## Modelos lineares de probabilidade","",md(est),
 "","## Barras da figura 3 da RAND, valores aproximados","",md(fig3),"",
 "## Ambiente","","~~~",capture.output(sessionInfo()),"~~~"),"processed/resultados.md")
