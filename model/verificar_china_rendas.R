# Rscript --vanilla model/verificar_china_rendas.R
# Exercício sintético. Países ordenados por posição na janela (líder, seguidor).
destino <- "quality_reports/2026-12-15_china-rendas-resultados.md"
beta <- 4
cap <- 14
q <- c(10,9)
P <- 8
massa <- 24.5
# Rendas de licença quando ambos retêm e quando só o seguidor abre.
d <- q[1]-q[2]
r <- (q[2]-P)/(q[1]-P)
R <- massa*d*c(4,r)/(4-r)^2
mono <- massa*d/4
stopifnot(max(abs(R-c(8,1)))<1e-10,abs(mono-6.125)<1e-10)
receita <- function(a,R,mono) {
  if(a[1]) return(c(0,0))
  if(a[2]) return(c(mono,0))
  R
}
# g=0, hardware igual, B=0, caixa independente >=1.
escolha <- function(w,pi,m,k,lambda,teste) {
  stopifnot(w>=1,k>=0,lambda>=0,m>=0)
  x <- w+pi
  if(k==0) {
    stopifnot(m==0)
    return(c(s=0,I=min(x,cap),custo=0))
  }
  raiz <- (k*lambda-x+sqrt((x+k*lambda)^2+4*k*beta))/2
  s <- max(m,min(cap-x,raiz))
  if(teste) {
    vel <- function(t) {
      i <- pmin(x+t,cap)
      beta*log(i)+lambda*(pi+i)-t^2/(2*k)
    }
    grade <- seq(m,max(m,cap-x)+1,length.out=10001)
    stopifnot(max(vel(grade))<=vel(s)+1e-9)
  }
  c(s=s,I=min(x+s,cap),custo=s^2/(2*k))
}
jogo <- function(w,k,lambda,teste=FALSE,niveis=c(10,9),publico=8) {
  stopifnot(length(k)==2,k[1]>0,length(w)==2)
  q <- niveis
  P <- publico
  stopifnot(q[1]>q[2],q[2]>=P,P>=0)
  d <- q[1]-q[2]
  r <- (q[2]-P)/(q[1]-P)
  R <- massa*d*c(4,r)/(4-r)^2
  mono <- massa*d/4
  perfis <- list(FF=c(FALSE,FALSE),OF=c(TRUE,FALSE))
  if(k[2]>0) perfis <- c(perfis,list(FO=c(FALSE,TRUE),OO=c(TRUE,TRUE)))
  perfil <- function(a) {
    pi <- receita(a,R,mono)
    detalhe <- function(i) {
      recusa <- a
      recusa[i] <- FALSE
      m <- receita(recusa,R,mono)[i]-pi[i]
      v <- escolha(w[i],pi[i],m,k[i],lambda,teste)
      stopifnot(pi[i]+v[1]>=receita(recusa,R,mono)[i]-1e-10)
      c(pi=pi[i],m=m,v)
    }
    x <- rbind(detalhe(1),detalhe(2))
    t <- pmax(q,max(c(P,q[a])))+beta*log(x[,"I"])
    y <- x[,"pi"]+x[,"I"]
    u <- t-rev(t)+lambda*y-x[,"custo"]
    cbind(x,t,y,u)
  }
  v <- lapply(perfis,perfil)
  a <- v$OF[1,"u"]-v$FF[1,"u"]
  b <- if(k[2]>0) v$FO[2,"u"]-v$FF[2,"u"] else NA_real_
  # Checagem da decomposição pela renda perdida, cópia e custo adicional.
  custo <- function(i,pub) {
    ganho <- function(z) beta*log(z[i,"I"])+lambda*z[i,"I"]-z[i,"custo"]
    ganho(v$FF)-ganho(pub)
  }
  stopifnot(custo(1,v$OF)>=R[1]^2/(2*k[1])-1e-9,
            abs(a-(beta*log(v$FF[2,"I"]/v$OF[2,"I"])-d-lambda*R[1]-custo(1,v$OF)))<1e-9)
  ap <- bp <- NA_real_
  if(k[2]>0) {
    ap <- v$OO[1,"u"]-v$FO[1,"u"]
    bp <- v$OO[2,"u"]-v$OF[2,"u"]
    km <- beta*log(v$FO[1,"I"]/v$OO[1,"I"])+lambda*(v$FO[1,"I"]-v$OO[1,"I"])-
          v$FO[1,"custo"]+v$OO[1,"custo"]
    stopifnot(km>=mono^2/(2*k[1])-1e-9,
      abs(ap-(beta*log(v$FO[2,"I"]/v$OO[2,"I"])-d-lambda*mono-km))<1e-9,
      abs(bp-beta*log(v$OF[1,"I"]/v$OO[1,"I"]))<1e-9,bp>= -1e-9,
      abs(b-(beta*log(v$FF[1,"I"]/v$FO[1,"I"])-lambda*R[2]-custo(2,v$FO)))<1e-9)
  }
  # Testar as duas melhores respostas, com retenção em empate.
  melhor <- function(nome,i) {
    acoes <- perfis[[nome]]
    alt <- acoes
    alt[i] <- !alt[i]
    outro <- paste(ifelse(alt,"O","F"),collapse="")
    if(!outro %in% names(v)) return(TRUE)
    ganho <- v[[nome]][i,"u"]-v[[outro]][i,"u"]
    if(acoes[i]) ganho>1e-10 else ganho>= -1e-10
  }
  eq <- names(v)[vapply(names(v),function(p) melhor(p,1)&&melhor(p,2),logical(1))]
  if(length(eq)==0) {
    stopifnot(a*ap<0,b*bp<0)
    prob <- c(b/(b-bp),a/(a-ap))
    stopifnot(all(prob>0 & prob<1),abs(a*(1-prob[2])+ap*prob[2])<1e-9,
              abs(b*(1-prob[1])+bp*prob[1])<1e-9)
    eq <- paste("Misto",paste(fmt(prob),collapse=", "))
  }
  list(a=a,b=b,ap=ap,bp=bp,eq=paste(eq,collapse=" ou "),v=v)
}
tipos <- list("Somente líder decide"=list(c(9,1),c(100,0)),
              "Apoio caro ao seguidor"=list(c(9,1),c(100,0.1)),
              "Apoio intermediário"=list(c(9,1),c(100,1)),
              "Mesmo custo baixo"=list(c(9,1),c(100,100)),
              "Posições invertidas"=list(c(1,9),c(0.1,100)))
avaliar <- function(j,l,teste=TRUE) jogo(tipos[[j]][[1]],tipos[[j]][[2]],l,teste)
fmt <- function(x) ifelse(is.na(x),"n.a.",sprintf("%.6f",x))
linha <- function(...) paste0("|",paste(c(...),collapse="|"),"|")
tab1 <- tab2 <- character()
for(j in seq_along(tipos)) for(l in c(0,0.05,0.1,0.25)) {
  g <- avaliar(j,l)
  tab1 <- c(tab1,linha(names(tipos)[j],fmt(l),fmt(g$a),fmt(g$b),fmt(g$ap),fmt(g$bp),g$eq))
  for(n in names(g$v)) {
    t <- g$v[[n]]
    tab2 <- c(tab2,linha(j,fmt(l),n,fmt(c(t[,"s"],t[,"I"],t[,"t"],t[,"u"]))))
  }
}
zero <- function(j) uniroot(function(l) avaliar(j,l,FALSE)$a,c(0,0.25),tol=1e-12)$root
cortes <- c(zero(1),zero(2))
stopifnot(abs(cortes[1]-(4*log(2)-1-0.32)/8)<1e-10,
          cortes[2]<cortes[1],avaliar(2,0.05)$a>0,avaliar(2,0.25)$a<0,
          avaliar(3,0)$a<0,avaliar(4,0)$a<0)
texto <- c("# Renda nacional e fechamento na liderança","",
 "Exercícios sintéticos. Reproduzir com `Rscript --vanilla model/verificar_china_rendas.R`. Ponto decimal. Primeira letra e primeira coluna de cada par para a líder. F retém e O publica. A e B são ganhos de abrir contra uma rival fechada, respectivamente da líder e da seguidora. A2 e B2 usam uma rival aberta. Empates contra ação pura favorecem retenção com tolerância de 1e-10. Na ausência de solução pura estrita por ciclo, informam-se as probabilidades de abrir (líder, seguidora). n.a. indica ação indisponível.",
 "","Capacidades (10,9), cópia 8, massa 24.5, teto 14, beta 4, g e retorno complementar nulos, hardware igual. Em ordem de linha, os pares (caixas independentes, parâmetros fiscais) são ((9,1),(100,0)), ((9,1),(100,0.1)), ((9,1),(100,1)), ((9,1),(100,100)) e ((1,9),(0.1,100)). Zero fiscal na primeira comparação desativa publicação e subsídio da seguidora. Peso material comum. O último caso troca os países de posição mantendo seus recursos e custos do segundo caso.",
 "",paste("Raízes do ganho da líder nas duas primeiras configurações (busca entre 0 e 0.25) —",paste(fmt(cortes),collapse=" e ")),
 "","Tabela 1. Ganhos de abrir e equilíbrios selecionados por configuração e peso da renda nacional.","",
 "|Configuração|Peso|A|B|A2|B2|Equilíbrio|","|---|---:|---:|---:|---:|---:|---|",tab1,"",
 "Tabela 2. Transferências, investimentos, níveis após treino e utilidades nacionais em cada perfil. As configurações seguem a ordem da tabela 1. L indica líder e S seguidora.","",
 "|Config.|Peso|Perfil|s L|s S|I L|I S|q L|q S|G L|G S|",
 "|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|",tab2,"",
 "As transferências foram comparadas a 10001 pontos por problema com escolha fiscal. Também foram verificadas adesão, decomposições, melhores respostas e a raiz analítica do caso unilateral. Tolerância para ganho na grade de 1e-9.")
# Duas decisões de uma janela, com o estado gerado pela primeira.
inicial <- c(10,9)
w0 <- c(1,9)
k0 <- c(0.1,3)
peso <- 0.1
g1 <- jogo(w0,k0,peso,TRUE,inicial,0)
stopifnot(g1$eq=="FO",g1$v$FF[1,"t"]>g1$v$FF[2,"t"],
          g1$v$FO[1,"t"]<g1$v$FO[2,"t"])
sequencia <- rev(g1$v$FO[,"t"])
g2 <- jogo(rev(w0),rev(k0),peso,TRUE,sequencia,inicial[2])
stopifnot(g2$eq=="FF",g2$a<0,g2$ap<0)
detalhe_janela <- function(z,etapa) {
  vapply(names(z$v), function(n) {
    t <- z$v[[n]]
    if(etapa==1) t <- t[2:1,]
    linha(etapa,n,fmt(c(t[,"pi"],t[,"s"],t[,"I"],t[,"t"],t[,"u"])))
  },character(1))
}
texto <- c(texto,"","Tabela 3. Duas escolhas de uma janela, sem antecipar a política posterior. Colunas por país. Perfis ordenados pela liderança inicial de cada janela. Na primeira os EUA lideram (10 contra 9, P=0). Na segunda a China lidera, com os níveis gerados por FO e P=9. Caixa, parâmetro fiscal e peso são (9,3,0.1) na China e (1,0.1,0.1) nos EUA.","",
 "|Janela|Perfil|R CN|R EUA|s CN|s EUA|I CN|I EUA|q CN|q EUA|G CN|G EUA|",
 "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",detalhe_janela(g1,1),detalhe_janela(g2,2),"",
 paste("Equilíbrios selecionados por janela —",g1$eq,"e",g2$eq),
 paste("Ganhos chineses de abrir contra retenção e contra publicação na segunda janela —",
       fmt(g2$a),"e",fmt(g2$ap)))
writeLines(texto,destino)
