# Executar da raiz de IA-dem. Parâmetros e equações de ia_diffusion.Rmd, A.1–A.5.
# Cálculos sintéticos. As desigualdades que cobrem intervalos usam limites
# analíticos da nota, nunca uma contagem de raízes por grade.
options(OutDec = ".")
destino <- "quality_reports/2026-12-18_ia_reacao_contas.md"
stopifnot(file.exists("ia_diffusion.Rmd"), dir.exists(dirname(destino)))
tol <- 1e-10
igual <- function(x,y) stopifnot(all(is.finite(c(x,y))), all(abs(x-y)<tol))
mu <- 1.50
h <- 0.05
v <- 0.60
R <- 0.10
phi <- 0.20
custo <- (1+phi)*R
c_a <- 0.50
bF <- 0.628
lF <- 0.50
# m = zbar = 1. T e Q se referem à exigência de certificação.
a <- function(n,l) n*l*(1-n)/c_a
D <- function(n) n-n^2/2
Tlim <- function(n,l) (1-a(n,l))*D(n)/a(n,l)
Q <- function(n,l) l*(1-n)*(1-a(n,l))
prob <- function(n,l,media) pmax(0,pmin(1,(media+h-Tlim(n,l))/(2*h)))
res <- function(n,b,l) n+Q(n,l)-b
raiz <- function(b,l) {
  # Para 0 < n < 1 vale -Q'(n) < l*(1+l/c_a), estrito mesmo se o teto é 1.
  stopifnot(l>0,l<b,b<1,l<=c_a,l*(1+l/c_a)<=1)
  uniroot(res, c(b-l,b), b=b, l=l, tol=1e-14, check.conv=TRUE)$root
}
nF <- raiz(bF,lF)
aF <- a(nF,lF)
qF <- Q(nF,lF)/lF
tf <- max(Tlim(c(bF-lF,bF),lF))
stopifnot(tf < mu-h)
igual(c(nF,aF,qF,D(nF)),c(.4,.24,.456,.32))
VF <- mu*aF-(1-aF)*D(nF)
UF <- nF+VF
igual(UF,.5168)
igual(v*aF-custo,.024)

# Verificação da ausência de outras raízes de adoção sob abertura.
# Nos intervalos abaixo, T cresce (d > 2*(1-n)^3) e Q decresce.
# Logo n + pi(n)*Q(n) <= direita + pi(esquerda)*Q(esquerda).
certificado <- function(b,l,media,cortes) {
  stopifnot(c_a/l>2*(1-(b-l))^3,all(diff(c(b-l,cortes,b))>0))
  fim <- tail(cortes,1)
  stopifnot(Tlim(fim,l)>media+h)
  if (length(cortes)==1) return(numeric())
  esq <- head(cortes,-1)
  dir <- tail(cortes,-1)
  # Antes do primeiro corte, n+Q(n) cresce estritamente.
  limites <- c(cortes[1]+Q(cortes[1],l),dir+prob(esq,l,media)*Q(esq,l))
  stopifnot(all(limites<b))
  limites
}

cenario <- function(b,l) {
  stopifnot(b<=bF,l<lF,Tlim(b,l)>mu+h)
  fixo <- b-l*qF
  exig <- raiz(b,l)
  igual(res(exig,b,l),0)
  qex <- Q(exig,l)/l
  ganhoCex <- v*(aF-a(exig,l))-custo
  stopifnot(ganhoCex<0)
  c(b=b,l=l,fixo=fixo,exig=exig,aex=a(exig,l),qex=qex,
    aberto=b,china=v*aF-custo,eua=b-UF,lucro=b-nF*(1-qF),
    china_exig=ganhoCex,limiar=(b-nF+(1-aF)*D(nF))/aF)
}
b <- .53
l <- .30
stopifnot(c_a/l>2*(1-b+l)^3,Tlim(b-l,l)>mu+h)
principal <- cenario(b,l)
minimo <- cenario(.56,.36)
lim1 <- certificado(.56,.36,mu,c(.35,.40,.43))
lim2 <- certificado(b,l,1.80,c(.36,.37))
stopifnot(tf<1.80-h, .35+h<.5, Tlim(b-l,l)>.35+h)
for (x in list(principal,minimo)) {
  stopifnot(x["fixo"]<nF,x["exig"]<nF,x["aberto"]>nF,
            x["china"]>0,x["eua"]>0,x["lucro"]>0)
}
igual(principal["eua"],.0132)
igual(minimo["eua"],.0432)
igual(nF+l*qF,.5368)
stopifnot(UF>nF+.25*qF, b>UF, b<nF+l*qF, nF+Q(nF,l)>nF+l*qF,
          c_a/l>2*(1-UF+l)^3,Tlim(UF-l,l)>mu+h)
out <- c("# Verificação numérica da reação de Washington", "",
  "Cenários sintéticos de uma geração e um parceiro por vez. Valores em fração ou unidades de pagamento do modelo.",
  "", "Fonte de cálculo em `model/verificar_ia_reacao_indispensavel.R`. Ver a nota para a prova dos limites.", "",
  sprintf("Fechado: n = %.8f, a = %.8f, q = %.8f, max T = %.8f, V = %.8f, U = %.8f.",nF,aF,qF,tf,VF,UF),
  "", "| Medida | Dois parâmetros | Um parâmetro |", "|---|---:|---:|",
  sprintf("| %s | %.9f | %.9f |",c("Vantagem b","Perda se houver corte","Participação a risco fixo",
    "Participação com exigência mantida","Alinhamento com exigência mantida","Risco com exigência mantida",
    "Participação com abertura ótima","Ganho de Pequim","Ganho de Washington","Variação de lucro americano",
    "Ganho de Pequim se a exigência persistisse","Limiar algébrico da média, condicionado aos padrões políticos"),principal,minimo),
  "",sprintf("Mínimo de T aberto no exemplo principal = %.9f. Limites estritos de b para ganho americano e queda a risco fixo = %.4f e %.4f.",Tlim(b-l,l),UF,nF+l*qF),
  "",sprintf("Limites para excluir raízes no exemplo de um parâmetro = %s. T em 0,43 = %.8f.",paste(sprintf("%.8f",lim1),collapse=", "),Tlim(.43,.36)),
  "",sprintf("Exemplo principal com média 1,80, limites = %s. T em 0,37 = %.8f. Ganho de Washington = %.8f.",paste(sprintf("%.8f",lim2),collapse=", "),Tlim(.37,l),b-nF-1.80*aF+(1-aF)*D(nF)),
  "", "Todas as verificações passaram.", "", R.version.string)
writeLines(enc2utf8(out),destino,useBytes=TRUE)
