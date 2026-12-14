"""Exemplo numerico: capacidade disruptiva derivada da producao (IA-dem, caminho 1).

Uso, a partir da raiz do projeto:

    python3 -I model/verificar_exemplo_capacidade_disruptiva.py

O script resolve a economia e o jogo politico descritos em
model/exemplo_capacidade_disruptiva.md por metodos numericos que nao usam as
formulas fechadas (bissecao, busca de secao aurea, varredura em grade), compara
cada grandeza com a formula fechada correspondente e grava as tabelas em
quality_reports/2026-12-11_exemplo-capacidade-disruptiva-resultados.md.

Alem dos dois paineis da nota (theta = 0 e theta = 0,5, com c = 1), roda
cenarios so de verificacao, com c diferente de 1 e com o limite fisico ativo,
para que as formulas sejam conferidas onde cada termo de fato decide.

Usa apenas a biblioteca padrao. Nao ha aleatoriedade.
"""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

# ---------------------------------------------------------------------------
# Parametros do exemplo
# ---------------------------------------------------------------------------
ALPHA: float = 0.75          # parcela do gasto no bem A (Cobb-Douglas); s_0 = 0,25 como em novembro
C_COORD: float = 1.0         # custo de coordenacao por trabalhador (quadratico), comum aos setores
THETAS: tuple[float, ...] = (0.0, 0.5)  # fracao do excedente preservada pelo proprietario na paralisacao
# Cenarios (theta, c) usados so para conferir formulas; nao entram nas tabelas da nota.
CENARIOS_EXTRAS: tuple[tuple[float, float], ...] = (
    (0.0, 4.0),    # c != 1; dissuasao de tres grupos ativa antes de a_m
    (0.5, 0.25),   # c != 1 com rho != 1
    (0.8, 0.01),   # limite fisico ativo no caso de tres grupos
)
A_GRID: tuple[float, ...] = (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95)
TAU_STEPS: int = 20000       # pontos da grade de aliquotas em cada varredura
PASSOS_LATERAIS: int = 2000  # pontos da grade no teste de pagamentos laterais

TOL_ROOT: float = 1e-13      # largura final do intervalo na bissecao
TOL_GOLD_REL: float = 1e-9   # largura final relativa na secao aurea
TOL_EXATA: float = 1e-10     # grandezas obtidas so por bissecao
TOL_COMPARE: float = 1e-6    # grandezas que passam pela secao aurea (precisao ~1e-8 no maximizador)
FOLGA_VIAVEL: float = 1e-12  # folga numerica na comparacao oposicao >= ganho do proprietario
TAU_MINIMO: float = 1e-6     # abaixo disso a aliquota e tratada como zero nos rotulos

RAIZ: Path = Path(__file__).resolve().parent.parent
SAIDA: Path = RAIZ / "quality_reports" / "2026-12-11_exemplo-capacidade-disruptiva-resultados.md"

Economia = dict[str, float]
Oposicao = Callable[[float, Economia, float], float]


@dataclass
class Comparacao:
    """Uma comparacao entre solucao numerica e formula fechada."""

    nome: str
    erro: float
    tol: float
    tipo: str
    ok: bool


# ---------------------------------------------------------------------------
# Ferramentas numericas
# ---------------------------------------------------------------------------
def bissecao(f: Callable[[float], float], lo: float, hi: float,
             tol: float = TOL_ROOT, max_iter: int = 500) -> float:
    """Raiz de f continua com uma unica troca de sinal em [lo, hi]; exige f(lo) <= 0 <= f(hi)."""
    f_lo, f_hi = f(lo), f(hi)
    if f_lo > 0 or f_hi < 0:
        raise ValueError(f"bissecao sem troca de sinal: f({lo})={f_lo}, f({hi})={f_hi}")
    for _ in range(max_iter):
        meio = 0.5 * (lo + hi)
        if f(meio) <= 0:
            lo = meio
        else:
            hi = meio
        if hi - lo < tol:
            break
    else:
        raise RuntimeError("bissecao nao convergiu em max_iter iteracoes")
    return 0.5 * (lo + hi)


def secao_aurea_max(f: Callable[[float], float], lo: float, hi: float,
                    tol_rel: float = TOL_GOLD_REL, max_iter: int = 500) -> float:
    """Maximizador de f unimodal em [lo, hi]; para quando o intervalo encolhe a tol_rel da largura inicial."""
    if hi <= lo:
        return lo
    limite = tol_rel * (hi - lo)
    r = (math.sqrt(5.0) - 1.0) / 2.0
    x1 = hi - r * (hi - lo)
    x2 = lo + r * (hi - lo)
    f1, f2 = f(x1), f(x2)
    for _ in range(max_iter):
        if f1 < f2:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + r * (hi - lo)
            f2 = f(x2)
        else:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - r * (hi - lo)
            f1 = f(x1)
        if hi - lo < limite:
            break
    else:
        raise RuntimeError("secao aurea nao convergiu em max_iter iteracoes")
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# Economia: solucao numerica a partir das primitivas
# ---------------------------------------------------------------------------
def economia_numerica(a: float, alpha: float, theta: float) -> Economia:
    """Equilibrio do exemplo para a fracao automatizada a em [0, 1).

    Primitivas: salario e preco de servicos iguais a 1 (numerario); preco do
    bem A igual a 1 (preco-limite da tecnologia tradicional); gasto em A igual
    a alpha * Y; cada unidade de A exige (1 - a) unidades de trabalho.
    """
    if not 0.0 <= a < 1.0:
        raise ValueError("a deve estar em [0, 1)")

    def excesso_servicos(y: float) -> float:
        """Demanda menos oferta de servicos quando a renda total e y."""
        emprego_a = (1.0 - a) * alpha * y
        oferta_servicos = 1.0 - emprego_a
        demanda_servicos = (1.0 - alpha) * y
        return demanda_servicos - oferta_servicos

    y = bissecao(excesso_servicos, 1.0, 1.0 / (1.0 - alpha))
    emprego_a = (1.0 - a) * alpha * y
    servicos = 1.0 - emprego_a
    excedente = alpha * y - emprego_a  # receita de A menos custo de oportunidade do trabalho

    # Barganha de Nash simetrica sobre o excedente. Em caso de paralisacao o
    # proprietario preserva theta * excedente e os trabalhadores ficam sem renda
    # acima do salario de servicos.
    teto = (1.0 - theta) * excedente

    def produto_nash(x: float) -> float:
        """Produto de Nash quando os trabalhadores recebem x acima do salario de servicos."""
        return x * (excedente - x - theta * excedente)

    renda_trab = secao_aurea_max(produto_nash, 0.0, teto) if teto > 0 else 0.0
    lucro = excedente - renda_trab
    salario_a = 1.0 + renda_trab / emprego_a
    # Perda do proprietario, por trabalhador, se os trabalhadores de A param o
    # periodo inteiro: capacidade disruptiva por pessoa.
    d_a = (lucro - theta * excedente) / emprego_a
    return {
        "a": a, "Y": y, "L_A": emprego_a, "s": servicos, "excedente": excedente,
        "w_A": salario_a, "lucro": lucro, "d_A": d_a,
    }


def economia_fechada(a: float, alpha: float, theta: float) -> Economia:
    """Formulas fechadas do exemplo (secoes 2 e 3 da nota)."""
    beta = (1.0 - theta) / 2.0
    y = 1.0 / (1.0 - a * alpha)
    emprego_a = alpha * (1.0 - a) / (1.0 - a * alpha)
    excedente = a * alpha / (1.0 - a * alpha)
    salario_a = 1.0 + beta * a / (1.0 - a)
    return {
        "a": a, "Y": y, "L_A": emprego_a, "s": (1.0 - alpha) / (1.0 - a * alpha),
        "excedente": excedente, "w_A": salario_a, "lucro": (1.0 - beta) * excedente,
        "d_A": salario_a - 1.0,
    }


# ---------------------------------------------------------------------------
# Eleicoes, imposto e jogo politico
# ---------------------------------------------------------------------------
def transferencia(tau: float, y_total: float) -> float:
    """Transferencia por pessoa com custo quadratico da tributacao."""
    return (tau - 0.5 * tau * tau) * y_total


def interesse(tau: float, renda: float, y_total: float) -> float:
    """Ganho de um eleitor com renda dada por ter a aliquota tau em vez de zero."""
    return transferencia(tau, y_total) - tau * renda


def aliquota_ideal_numerica(renda: float, y_total: float) -> float:
    """Aliquota preferida por um eleitor com a renda dada."""
    return secao_aurea_max(
        lambda tau: (1.0 - tau) * renda + transferencia(tau, y_total), 0.0, 1.0
    )


def renda_do_mediano(eco: Economia) -> tuple[str, float]:
    """Grupo majoritario entre os trabalhadores (o proprietario tem medida zero)."""
    if eco["L_A"] > 0.5:
        return "A", eco["w_A"]
    return "S", 1.0


def oposicao_maxima_tres_grupos(tau: float, eco: Economia, c: float) -> float:
    """Maior oposicao que o grupo A aceita impor para defender a aliquota tau.

    Os trabalhadores de servicos nao impoem perda ao proprietario (d_S = 0).
    Esforco por trabalhador limitado a 1 (o periodo inteiro).
    """
    capacidade = eco["L_A"] * eco["d_A"] ** 2 / c            # M_A
    valor_grupo = eco["L_A"] * max(interesse(tau, eco["w_A"], eco["Y"]), 0.0)
    disposto = math.sqrt(2.0 * capacidade * valor_grupo)
    limite_fisico = eco["L_A"] * eco["d_A"]
    return min(disposto, limite_fisico)


def oposicao_maxima_federacao_unica(tau: float, eco: Economia, c: float) -> float:
    """Mesma conta se uma federacao unica somasse o interesse de todos os trabalhadores."""
    capacidade = eco["L_A"] * eco["d_A"] ** 2 / c
    valor_total = (
        eco["L_A"] * interesse(tau, eco["w_A"], eco["Y"])
        + eco["s"] * interesse(tau, 1.0, eco["Y"])
    )
    disposto = math.sqrt(2.0 * capacidade * max(valor_total, 0.0))
    limite_fisico = eco["L_A"] * eco["d_A"]
    return min(disposto, limite_fisico)


def aliquota_sustentada_numerica(eco: Economia, c: float, tau_max: float,
                                 oposicao: Oposicao, passos: int = TAU_STEPS) -> float:
    """Maior aliquota em [0, tau_max] que a oposicao consegue defender.

    Varre a grade inteira, sem supor que o conjunto viavel seja um intervalo.
    A aliquota tau e defendida se a oposicao maxima cobre o ganho do
    proprietario com a restricao, tau * lucro. Com tau_max igual ao ideal do
    mediano devolve a aliquota de equilibrio; com tau_max = 1, o teto de
    dissuasao.
    """
    melhor = 0.0
    if tau_max <= 0.0:
        return melhor
    for k in range(passos + 1):
        tau = tau_max * k / passos
        ganho_restricao = tau * eco["lucro"]
        if oposicao(tau, eco, c) >= ganho_restricao - FOLGA_VIAVEL:
            melhor = tau
    return melhor


def aliquotas_fechadas(eco: Economia, c: float, theta: float) -> dict[str, float]:
    """Formulas fechadas das aliquotas (secao 5 da nota).

    Devolve o ideal do mediano, os dois termos de cada teto (dissuasao e limite
    fisico), os tetos e as aliquotas de equilibrio.
    """
    beta = (1.0 - theta) / 2.0
    rho = ((1.0 - beta) / beta) ** 2
    teto_fisico = beta / (1.0 - beta)
    _, renda = renda_do_mediano(eco)
    ideal = max(0.0, 1.0 - renda / eco["Y"])
    dissuasao_tres = max(0.0, 2.0 * (eco["Y"] - eco["w_A"]) / (eco["Y"] + c * rho))
    dissuasao_unica = 2.0 * eco["lucro"] / (eco["Y"] + eco["L_A"] * c * rho)
    teto_tres = min(dissuasao_tres, teto_fisico, 1.0)
    teto_unica = min(dissuasao_unica, teto_fisico, 1.0)
    return {
        "ideal": ideal,
        "teto_fisico": teto_fisico,
        "dissuasao_tres": dissuasao_tres,
        "dissuasao_unica": dissuasao_unica,
        "teto_tres": teto_tres,
        "teto_unica": teto_unica,
        "tres_grupos": min(ideal, teto_tres),
        "federacao_unica": min(ideal, teto_unica),
    }


def restricao_ativa(ideal: float, dissuasao: float, teto_fisico: float) -> str:
    """Nome do termo que determina a aliquota de equilibrio."""
    if ideal <= TAU_MINIMO:
        return "ideal nulo"
    if dissuasao <= 0.0:
        return "sem interesse"
    if ideal <= min(dissuasao, teto_fisico):
        return "ideal do mediano"
    if dissuasao <= teto_fisico:
        return "dissuasão"
    return "limite físico"


def falhas_pagamentos_laterais(eco: Economia, passos: int = PASSOS_LATERAIS) -> list[str]:
    """Secao 7: para toda aliquota em (0, ideal de S], tres desigualdades.

    V_S > 0; o proprietario ganha comprando A; e o ganho do proprietario supera
    o interesse somado de todos os trabalhadores. O preco de A usado e o
    interesse bruto, L_A * V_A, que e um teto para o que A exigiria. Devolve a
    lista de aliquotas em que alguma desigualdade falha.
    """
    falhas: list[str] = []
    tau_max = 1.0 - 1.0 / eco["Y"]  # ideal do trabalhador de servicos
    for k in range(1, passos + 1):
        tau = tau_max * k / passos
        v_s = interesse(tau, 1.0, eco["Y"])
        v_a = interesse(tau, eco["w_A"], eco["Y"])
        ganho = tau * eco["lucro"]
        sobra = ganho - eco["L_A"] * max(v_a, 0.0)
        supera_todos = ganho > eco["L_A"] * v_a + eco["s"] * v_s
        if not (v_s > 0.0 and sobra > 0.0 and supera_todos):
            falhas.append(f"pagamentos laterais: a={eco['a']}, tau={tau}, V_S={v_s}, sobra={sobra}")
    return falhas


# ---------------------------------------------------------------------------
# Limiares
# ---------------------------------------------------------------------------
def limiares_numericos(alpha: float, theta: float) -> tuple[float, float]:
    """a_m: A deixa de ser maioria. a_0: o salario de A alcanca a renda media."""
    a_m = bissecao(lambda a: 0.5 - economia_numerica(a, alpha, theta)["L_A"], 0.0, 0.999)

    def salario_menos_media(a: float) -> float:
        """Salario de A menos renda media; negativo antes de a_0, positivo depois."""
        eco = economia_numerica(a, alpha, theta)
        return eco["w_A"] - eco["Y"]

    # Em a = 0 as duas grandezas valem 1; a busca comeca em a pequeno e positivo.
    a_0 = bissecao(salario_menos_media, 1e-6, 0.999)
    return a_m, a_0


def limiares_fechados(alpha: float, theta: float) -> tuple[float, float]:
    """Formulas fechadas de a_m e a_0."""
    beta = (1.0 - theta) / 2.0
    return (2.0 * alpha - 1.0) / alpha, (alpha - beta) / (alpha * (1.0 - beta))


# ---------------------------------------------------------------------------
# Execucao
# ---------------------------------------------------------------------------
def conferir(nome: str, numerico: float, fechado: float, tol: float, tipo: str,
             registro: list[Comparacao]) -> None:
    """Registra a comparacao; NaN conta como falha."""
    erro = abs(numerico - fechado)
    registro.append(Comparacao(nome, erro, tol, tipo, erro <= tol))


def analisar_cenario(theta: float, c: float, registro: list[Comparacao],
                     falhas: list[str], rotulos: Counter[str]) -> list[str]:
    """Confere um cenario (theta, c) e devolve as linhas de sua tabela em Markdown."""
    etiqueta = f"theta={theta}, c={c}"
    beta = (1.0 - theta) / 2.0
    a_m_num, a_0_num = limiares_numericos(ALPHA, theta)
    a_m_fec, a_0_fec = limiares_fechados(ALPHA, theta)
    conferir(f"a_m ({etiqueta})", a_m_num, a_m_fec, 1e-9, "limiar", registro)
    conferir(f"a_0 ({etiqueta})", a_0_num, a_0_fec, TOL_COMPARE, "limiar", registro)

    linhas: list[str] = []
    linhas.append(f"- A deixa de ser maioria em a_m = {a_m_num:.4f} (fórmula: {a_m_fec:.4f}).")
    linhas.append(f"- O salário de A alcança a renda média em a_0 = {a_0_num:.4f} "
                  f"(fórmula: {a_0_fec:.4f}).")
    linhas.append("")
    linhas.append("| a | Serviços (s) | Salário em A | Renda média Y | Lucro | Capacidade M_A | "
                  "Mediano | Ideal do mediano | Teto, três grupos | Equilíbrio, três grupos | "
                  "Termo ativo | Teto, federação única | Equilíbrio, federação única | "
                  "Termo ativo |")
    linhas.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")

    passo_teto = 1.0 / TAU_STEPS
    serie_a: list[float] = []
    serie_m_a: list[float] = []
    serie_teto_unica: list[float] = []
    serie_ideal_s: list[float] = []

    for a in A_GRID:
        ponto = f"a={a}, {etiqueta}"
        num = economia_numerica(a, ALPHA, theta)
        fec = economia_fechada(a, ALPHA, theta)
        for chave in ("Y", "L_A", "s", "excedente"):
            conferir(f"{chave} ({ponto})", num[chave], fec[chave], TOL_EXATA, "economia", registro)
        for chave in ("w_A", "d_A"):
            conferir(f"{chave} ({ponto})", num[chave], fec[chave],
                     TOL_COMPARE / num["L_A"], "barganha", registro)
        conferir(f"lucro ({ponto})", num["lucro"], fec["lucro"], TOL_COMPARE, "barganha", registro)
        conferir(f"identidade da renda ({ponto})",
                 num["L_A"] * num["w_A"] + num["s"] + num["lucro"], num["Y"],
                 TOL_EXATA, "identidade contabil", registro)

        capacidade = num["L_A"] * num["d_A"] ** 2 / c
        m_a_fechada = beta ** 2 * a ** 2 * ALPHA / (c * (1.0 - a) * (1.0 - a * ALPHA))
        conferir(f"M_A ({ponto})", capacidade, m_a_fechada,
                 TOL_COMPARE * max(1.0, m_a_fechada), "capacidade", registro)

        grupo, renda = renda_do_mediano(num)
        ideal_num = aliquota_ideal_numerica(renda, num["Y"])
        formulas = aliquotas_fechadas(fec, c, theta)
        conferir(f"aliquota ideal ({ponto})", ideal_num, formulas["ideal"],
                 TOL_COMPARE, "ideal do mediano", registro)

        # Aliquotas de equilibrio: maior aliquota defendida em [0, ideal do mediano].
        tres = aliquota_sustentada_numerica(num, c, ideal_num, oposicao_maxima_tres_grupos)
        unica = aliquota_sustentada_numerica(num, c, ideal_num, oposicao_maxima_federacao_unica)
        tol_equilibrio = 1.5 * max(ideal_num, 1e-12) / TAU_STEPS + TOL_COMPARE
        ativo_tres = restricao_ativa(formulas["ideal"], formulas["dissuasao_tres"],
                                     formulas["teto_fisico"])
        ativo_unica = restricao_ativa(formulas["ideal"], formulas["dissuasao_unica"],
                                      formulas["teto_fisico"])
        conferir(f"equilibrio tres grupos ({ponto})", tres, formulas["tres_grupos"],
                 tol_equilibrio, f"equilibrio: {ativo_tres}", registro)
        conferir(f"equilibrio federacao unica ({ponto})", unica, formulas["federacao_unica"],
                 tol_equilibrio, f"equilibrio: {ativo_unica}", registro)
        rotulos[f"três grupos: {ativo_tres}"] += 1
        rotulos[f"federação única: {ativo_unica}"] += 1

        # Tetos de dissuasao, sem o corte pelo ideal do mediano. Em a = 0 o lucro
        # e zero, toda aliquota passa no teste e o teto nao esta definido.
        if a > 0.0:
            teto_tres = aliquota_sustentada_numerica(num, c, 1.0, oposicao_maxima_tres_grupos)
            teto_unica = aliquota_sustentada_numerica(num, c, 1.0,
                                                      oposicao_maxima_federacao_unica)
            tol_teto = 2.0 * passo_teto + TOL_COMPARE
            conferir(f"teto tres grupos ({ponto})", teto_tres, formulas["teto_tres"],
                     tol_teto, "teto de dissuasao", registro)
            conferir(f"teto federacao unica ({ponto})", teto_unica, formulas["teto_unica"],
                     tol_teto, "teto de dissuasao", registro)
            serie_a.append(a)
            serie_m_a.append(capacidade)
            serie_teto_unica.append(teto_unica)
            serie_ideal_s.append(1.0 - 1.0 / num["Y"])
            # Teto de tres grupos: positivo antes de a_0 e zero depois.
            if a < a_0_num and not teto_tres > 2.0 * passo_teto:
                falhas.append(f"teto de tres grupos nao positivo antes de a_0 ({ponto}): {teto_tres}")
            if a > a_0_num and teto_tres != 0.0:
                falhas.append(f"teto de tres grupos positivo depois de a_0 ({ponto}): {teto_tres}")
            falhas.extend(f"{texto} ({etiqueta})" for texto in falhas_pagamentos_laterais(num))
            texto_teto_tres, texto_teto_unica = f"{teto_tres:.3f}", f"{teto_unica:.3f}"
        else:
            texto_teto_tres, texto_teto_unica = "n.d.", "n.d."

        linhas.append(
            f"| {a:.2f} | {num['s']:.3f} | {num['w_A']:.3f} | {num['Y']:.3f} | "
            f"{num['lucro']:.3f} | {capacidade:.3f} | {grupo} | {ideal_num:.3f} | "
            f"{texto_teto_tres} | {tres:.3f} | {ativo_tres} | "
            f"{texto_teto_unica} | {unica:.3f} | {ativo_unica} |"
        )

    # Monotonicidade em a > 0 das grandezas de que tratam os Resultados da nota.
    for i in range(1, len(serie_m_a)):
        trecho = f"({etiqueta}), entre a={serie_a[i - 1]} e a={serie_a[i]}"
        if not serie_m_a[i] > serie_m_a[i - 1]:
            falhas.append(f"M_A nao crescente {trecho}")
        if not serie_teto_unica[i] >= serie_teto_unica[i - 1] - passo_teto:
            falhas.append(f"teto da federacao unica decrescente {trecho}")
        if not serie_ideal_s[i] > serie_ideal_s[i - 1]:
            falhas.append(f"ideal do trabalhador de servicos nao crescente {trecho}")
    linhas.append("")
    return linhas


def rodar() -> None:
    """Calcula as tabelas, confere com as formulas fechadas e grava o relatorio."""
    if not 0.5 < ALPHA < 1.0:
        raise ValueError("o exemplo supoe 1/2 < alpha < 1, para que a_m esteja em (0, 1)")
    for theta, c in tuple((t, C_COORD) for t in THETAS) + CENARIOS_EXTRAS:
        if not 0.0 <= theta < 1.0 or (1.0 - theta) / 2.0 >= ALPHA:
            raise ValueError(f"theta={theta}: o exemplo supoe 0 <= theta < 1 e beta < alpha")
        if not c > 0.0:
            raise ValueError(f"c={c}: o custo de coordenacao deve ser positivo")

    registro: list[Comparacao] = []
    falhas: list[str] = []
    rotulos: Counter[str] = Counter()

    linhas: list[str] = []
    linhas.append("# Exemplo de capacidade disruptiva: resultados numéricos")
    linhas.append("")
    linhas.append("Gerado por `model/verificar_exemplo_capacidade_disruptiva.py`. "
                  "Modelo em `model/exemplo_capacidade_disruptiva.md`.")
    linhas.append("")
    linhas.append(f"Parâmetros das tabelas: alpha = {ALPHA}, c = {C_COORD}, d_S = 0, G_0 = 0. "
                  "Emprego total igual a 1 em todas as linhas.")
    linhas.append("")
    linhas.append("Teto: maior alíquota que a oposição consegue defender. Equilíbrio: o menor "
                  "entre o teto e o ideal do mediano. Termo ativo: o que determina o equilíbrio.")
    linhas.append("")

    for theta in THETAS:
        beta = (1.0 - theta) / 2.0
        linhas.append(f"## theta = {theta} (parcela dos trabalhadores no excedente: beta = {beta})")
        linhas.append("")
        linhas.extend(analisar_cenario(theta, C_COORD, registro, falhas, rotulos))

    apendice: list[str] = []
    apendice.append("## Apêndice: cenários só de verificação")
    apendice.append("")
    apendice.append("Não entram na nota. Servem para conferir as fórmulas com c diferente de 1 "
                    "e com o limite físico ativo.")
    apendice.append("")
    for theta, c in CENARIOS_EXTRAS:
        apendice.append(f"### theta = {theta}, c = {c}")
        apendice.append("")
        apendice.extend(analisar_cenario(theta, c, registro, falhas, rotulos))

    reprovadas = [item for item in registro if not item.ok]
    por_tipo = Counter(item.tipo for item in registro)
    pior = max(registro,
               key=lambda item: -1.0 if math.isnan(item.erro) else item.erro / item.tol)

    linhas.append("## Conferência")
    linhas.append("")
    linhas.append(f"- {len(registro)} comparações registradas, detalhadas por tipo abaixo; "
                  f"{len(reprovadas)} fora da tolerância.")
    linhas.append("- Economia, barganha, identidade contábil, ideal do mediano e limiares não "
                  "dependem de c: nos cenários de verificação com theta = 0 e theta = 0,5 essas "
                  "comparações repetem as dos painéis.")
    linhas.append("- Por tipo: " + "; ".join(f"{tipo}: {n}" for tipo, n in sorted(por_tipo.items())) + ".")
    linhas.append("- Termo ativo nas alíquotas de equilíbrio, somando todos os cenários: "
                  + "; ".join(f"{rotulo}: {n}" for rotulo, n in sorted(rotulos.items())) + ".")
    linhas.append(f"- Pior caso relativo à tolerância: {pior.nome}, erro {pior.erro:.2e} "
                  f"(tolerância {pior.tol:.2e}).")
    linhas.append("- Testes sem fórmula fechada: pagamentos laterais em toda a grade de alíquotas "
                  "até o ideal do trabalhador de serviços (V_S > 0, sobra do proprietário > 0 e "
                  "ganho do proprietário acima do interesse somado dos trabalhadores); "
                  "M_A crescente; teto da federação única não decrescente; teto de três grupos "
                  "positivo antes de a_0 e zero depois; ideal do trabalhador de serviços crescente. "
                  f"Falhas: {len(falhas)}.")
    linhas.append("")

    if reprovadas or falhas:
        linhas.append("## Falhas")
        linhas.append("")
        for item in reprovadas:
            linhas.append(f"- {item.nome}: erro {item.erro:.3e}, tolerância {item.tol:.3e}")
        for texto in falhas[:50]:
            linhas.append(f"- {texto}")
        if len(falhas) > 50:
            linhas.append(f"- (mais {len(falhas) - 50} falhas omitidas)")
        linhas.append("")

    linhas.extend(apendice)

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text("\n".join(linhas), encoding="utf-8")
    print("\n".join(linhas))
    print(f"\nGravado em {SAIDA}")
    if reprovadas or falhas:
        raise SystemExit(1)


if __name__ == "__main__":
    rodar()
