# Rscript --vanilla model/verificar_china_tarefas.R (a partir da raiz)
# Exercícios sintéticos. Sem entradas externas ou aleatórias.
options(scipen = 12)
destino <- "quality_reports/2026-12-15_china-tarefas-resultados.md"
M <- 24.5
mercado <- function(u, ch, p, abrir, massa = M) {
  publico <- max(0, p, if (abrir) ch else 0)
  q <- pmax(c(u, ch) - publico, 0)
  i <- which.max(q)
  h <- q[i]
  l <- min(q)
  preco <- c(0, 0)
  if (h > l) {
    preco[i] <- 2*h*(h-l)/(4*h-l)
    preco[3-i] <- l*(h-l)/(4*h-l)
  }
  # Integra demanda por interseção das desigualdades de utilidade.
  receita <- function(k, z) {
    if (z == 0 || q[k] == 0) return(0)
    outro <- 3-k
    a <- z/q[k]
    b <- 1
    if (q[k] == q[outro] && z > preco[outro]) return(0)
    if (q[k] > q[outro]) a <- max(a, (z-preco[outro])/(q[k]-q[outro]))
    if (q[k] < q[outro]) b <- min(b, (preco[outro]-z)/(q[outro]-q[k]))
    massa*z*max(0,b-a)
  }
  lucro <- vapply(1:2, function(k) receita(k, preco[k]), numeric(1))
  for (k in 1:2) {
    desvio <- vapply(seq(0,q[k],length.out=501), function(z) receita(k,z), numeric(1))
    stopifnot(max(desvio) <= lucro[k]+1e-9)
  }
  if (h>l) stopifnot(abs(lucro[i]-massa*4*h^2*(h-l)/(4*h-l)^2)<1e-9,
                     abs(lucro[3-i]-massa*h*l*(h-l)/(4*h-l)^2)<1e-9)
  list(pi=lucro, preco=preco, base=pmax(c(u,ch),publico))
}
caso <- function(u=10,ch=9,p=8,L=1,W=9,H=1,K=1,beta=4,teto=14,B=0,g=0,massa=M) {
  valor <- function(x) x+pmin(x,teto)
  fechado <- mercado(u,ch,p,FALSE,massa)
  politica <- function(o) {
    m <- mercado(u,ch,p,o,massa)
    caixa <- W+m$pi[2]
    A <- min(teto,L+m$pi[1])
    alvo <- valor(W+fechado$pi[2])-o*B
    piso <- if(alvo<=2*teto) alvo/2 else alvo-teto
    piso <- max(0,piso-caixa)
    stopifnot(valor(caixa+piso)>=alvo-1e-9)
    if(piso>0) stopifnot(valor(caixa+piso/2)<alvo)
    N <- function(s) pmin(teto,caixa+s)
    prox <- function(q,x) q+pmax(0,g+beta*log(x))
    us <- prox(m$base[1],A)
    diferenca <- function(s) prox(m$base[2],H*N(s))-us
    v <- function(s) diferenca(s)-s^2/(2*K)
    raiz <- (sqrt(caixa^2+4*K*beta)-caixa)/2
    candidato <- max(piso,min(teto-caixa,raiz))
    candidatos <- c(piso,candidato)
    s <- candidatos[which.max(v(candidatos))]
    grade <- seq(piso,max(piso,teto-caixa)+1,length.out=10001)
    stopifnot(max(v(grade))<=v(s)+1e-9, min(abs(grade-s))<0.002)
    c(m$preco,m$pi,A,piso,s,N(s),us,us+diferenca(s),diferenca(s),v(s),
      exp((us-m$base[2]-g)/beta)/N(s))
  }
  rbind(F=politica(FALSE),O=politica(TRUE))
}
# Inclui empates, cópia dominante, ambas as lideranças e ausência de cópia.
n <- 0
for(u in c(8,9,10)) for(ch in c(8,9,10)) for(p in c(0,7,8,9,10,11)){
  f <- mercado(u,ch,p,FALSE)
  o <- mercado(u,ch,p,TRUE)
  if(u>ch && ch>p) {
    stopifnot(abs((f$pi[1]-o$pi[1])/f$pi[2]-(2-(ch-p)/(4*(u-p))))<1e-9)
  }
  if(ch>u && u>p) stopifnot(abs(f$pi[2]/f$pi[1]-4*(ch-p)/(u-p))<1e-9)
  n <- n+2
}
cenarios <- list("Seguidora, P=8"=caso(),"Primeira abertura, P=0"=caso(p=0),
  "Seguidora, P=8.9"=caso(p=8.9),"Cópia já iguala a China"=caso(p=9),
  "EUA com caixa abundante"=caso(L=14),"Hardware H=0.9"=caso(H=0.9),
  "China líder"=caso(u=9,ch=10),
  "Líder, custo fiscal baixo (K=100)"=caso(u=9,ch=10,K=100),
  "Piso de capacidade ativo"=caso(H=0.05,L=0.01,g=-4),
  "Benefício complementar"=caso(B=2),
  "Primeira abertura, P=0 e K=3"=caso(p=0,K=3))
base <- cenarios[[1]]
stopifnot(all(abs(base["F",3:4]-c(8,1))<1e-9), abs(base["O",3]-6.125)<1e-9,
          base["O",12]>base["F",12],base["O",11]>0,base["F",11]<0,
          9+4*log(9)<base["O",9],cenarios[[7]]["F",12]>cenarios[[7]]["O",12],
          cenarios[[8]]["F",12]<cenarios[[8]]["O",12],
          cenarios[[2]]["F",12]>cenarios[[2]]["O",12],
          cenarios[[11]]["O",12]>cenarios[[11]]["F",12],
          cenarios[[11]]["O",11]>0,cenarios[[11]]["F",11]<0)
# Limiar do caixa americano no exemplo, antes de qualquer teto.
custo <- 4*log(base["F",8]/base["O",8])+(base["O",7]^2-base["F",7]^2)/2
Lcrit <- (base["F",3]-exp(custo/4)*base["O",3])/expm1(custo/4)
stopifnot(Lcrit>0,Lcrit+8<14,abs(diff(caso(L=Lcrit)[,12]))<1e-9)
fmt <- function(x) sprintf("%.6f",x)
linhas <- c("# Competição e ultrapassagem em uma janela de treino","",
 "Exemplos sintéticos. Reproduzir na raiz com `Rscript --vanilla model/verificar_china_tarefas.R`. Ponto decimal.",
 "","Base com U=10, C=9, P=8, M=24.5, W=9, L=1, H=1, K=1, beta=4, teto=14, B=g=0. Alterações conforme o script.",
 "",paste("Subjogos de preços verificados em grade de desvios unilaterais de 501 pontos por firma (incluindo bordas) —",n,"mais os cenários. Transferências comparadas com 10001 pontos por política e cenário. Tolerância absoluta de ganho 1e-9."),
 "",paste("Custo relativo de abrir no exemplo (perda chinesa de capacidade e custo fiscal adicional) =",fmt(custo),". L crítico =",fmt(Lcrit),"."),
 "", "Tabela 1. Preços, receitas e investimento na janela. F retém, O publica. A e N medem investimento americano e chinês, respectivamente.","",
 "|Cenário|Ação|Preço EUA|Preço China|Receita EUA|Receita China|A|Piso de adesão|Subsídio|N|",
 "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
tabela <- function(colunas) {
  unlist(lapply(names(cenarios),function(nome) {
    x <- cenarios[[nome]]
    vapply(rownames(x),function(j) paste0("|",paste(c(nome,j,fmt(x[j,colunas])),collapse="|"),"|"),character(1))
  }))
}
linhas <- c(linhas,tabela(1:8),"","Tabela 2. Capacidades seguintes, vantagem chinesa e valor líquido para o governo. A última coluna dá o limiar estrito de H com o investimento da linha fixado, quando a China parte atrás ou empatada após a publicação. Se já lidera e a capacidade americana seguinte continua inferior à chinesa herdada, o limiar não se aplica.","",
 "|Cenário|Ação|EUA|China|China menos EUA|Valor|H de paridade pelo treino|","|---|---|---:|---:|---:|---:|---:|",tabela(9:13))
writeLines(linhas,destino)
