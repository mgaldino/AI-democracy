"""Verificacao numerica: substituicao por IA a um custo, grupo unido e grupo em equipes.

IA-dem, passos 1 e 2 do programa de interesses materiais.

Uso, a partir da raiz do projeto:

    python3 -I model/verificar_exemplo_substituicao_e_divisao.py

O script resolve a economia, a barganha e os jogos politicos descritos em
model/exemplo_substituicao_e_divisao.md a partir das primitivas, por metodos
numericos que nao usam as formulas fechadas (bissecao, busca de secao aurea,
varredura em grade, teste de melhor resposta perfil a perfil). Compara cada
grandeza com a formula fechada correspondente e com os numeros feitos a mao na
nota, e grava o resultado em
quality_reports/2026-12-14_substituicao-divisao-resultados.md.

Alem do painel da nota (chi = 2,5; c = 1; K = 4), roda paineis com outros
custos de substituicao e cenarios so de verificacao (c != 1, K != 4, tetos de
viabilidade ativos).

Usa apenas a biblioteca padrao. Nao ha aleatoriedade. As duas ferramentas
numericas repetem as de model/verificar_exemplo_capacidade_disruptiva.py porque
o modo isolado (-I) nao poe o diretorio do script no caminho de importacao.
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Optional, Sequence

# ---------------------------------------------------------------------------
# Parametros
# ---------------------------------------------------------------------------
ALPHA: float = 0.75              # parcela do gasto no bem A, como no exemplo conferido
MASSA_FIXA: float = 3.0 / 22.0   # massa de cada equipe na comparacao com massa fixa (L_A/4 em a = 0,6)
A_GRID: tuple[float, ...] = (0.30, 0.40, 0.50, 0.60, 0.65, 0.70, 0.80, 0.90)
# Grade dos testes perfil a perfil: fora dos limiares a_n de todos os cenarios, onde
# "preferir parar" depende de uma igualdade exata.
A_GRID_PERFIS: tuple[float, ...] = (0.30, 0.45, 0.55, 0.58, 0.65, 0.80, 0.90)
# Aliquotas testadas perfil a perfil, como fracao da fronteira superior (a ultima fica acima
# dela). Fracoes fora de {1/4, 1/3, 1/2, 2/3, 3/4, 1}: com a fronteira no teto 1/r, o esforco
# de j equipes ativas e fracao * K / j, que assim nao cai exatamente em 1.
FRACOES_TAU: tuple[float, ...] = (0.20, 0.45, 0.90, 1.05)
# Aliquotas do teste de Nash do perfil sem esforco, como fracao da fronteira inferior.
FRACOES_INFERIOR: tuple[float, float] = (0.90, 1.10)

TAU_STEPS: int = 400         # pontos da grade logaritmica de aliquotas nas varreduras baratas
TAU_STEPS_NASH: int = 60     # idem, na varredura que roda o teste de Nash a cada aliquota
TAU_PISO: float = 1e-9       # menor aliquota das grades
TOL_ROOT: float = 1e-13      # largura final do intervalo na bissecao
TOL_GOLD_REL: float = 1e-9   # largura final relativa na secao aurea
TOL_EXATA: float = 1e-10     # grandezas obtidas so por bissecao
TOL_COMPARE: float = 1e-6    # grandezas que dependem da secao aurea (erro de ate 2,4e-8 em w_A)
# Fronteiras e equilibrio misto dependem de Y - w_A. O erro de w_A vindo da secao aurea (ate
# 2,4e-8 nos cenarios rodados) dividido pelo menor Y - w_A das grades (0,0226) da um limite
# superior de 1,1e-6 para o erro relativo das fronteiras; o x do equilibrio misto herda ate o dobro.
TOL_FRONTEIRA_REL: float = 1e-5
FOLGA_VIAVEL: float = 1e-11  # folga numerica em oposicao >= ganho do proprietario
FOLGA_LIMIAR: float = 1e-6   # folga, em unidades de s, na leitura fraca de "preferir parar"
TOL_PAYOFF: float = 1e-11    # ganho minimo para um desvio contar como lucrativo
TAU_MINIMO: float = 1e-6     # abaixo disso a fronteira e tratada como nula
PASSOS_DESVIO: int = 400     # grade de esforcos no teste de desvios do equilibrio misto

RAIZ: Path = Path(__file__).resolve().parent.parent
SAIDA: Path = RAIZ / "quality_reports" / "2026-12-14_substituicao-divisao-resultados.md"

Economia = dict[str, float]


@dataclass(frozen=True)
class Cenario:
    """Custo de substituicao, custo de coordenacao e numero de equipes de uma rodada."""

    chi: float
    c: float
    k: int
    rotulo: str
    no_painel: bool
    confere_nota: bool = False


CENARIOS: tuple[Cenario, ...] = (
    Cenario(2.5, 1.0, 4, "painel da nota", True, True),
    Cenario(1.8, 1.0, 4, "custo de substituição baixo", True),
    Cenario(4.0, 1.0, 4, "custo de substituição acima de alpha/(1-alpha)", True),
    Cenario(2.5, 4.0, 3, "só verificação: c = 4, K = 3", False),
    Cenario(1.8, 0.25, 2, "só verificação: c = 0,25, K = 2", False),
    Cenario(2.5, 0.01, 4, "só verificação: tetos de viabilidade ativos", False),
)

# Numeros feitos a mao em model/exemplo_substituicao_e_divisao.md (chi = 2,5; c = 1; K = 4).
# Secao 5, tabela principal. Colunas: Y, L_A, w_A, Pi, D, r, s, n*, fronteira inferior, superior.
TABELA_NOTA: dict[float, tuple[str, ...]] = {
    0.30: ("1,2903", "0,6774", "1,2143", "0,1452", "0,1452", "1,000", "0,667", "1", "0,0664", "0,0664"),
    0.40: ("1,4286", "0,6429", "1,3333", "0,2143", "0,2143", "1,000", "1,143", "2", "0,0697", "0,0784"),
    0.50: ("1,6000", "0,6000", "1,5000", "0,3000", "0,3000", "1,000", "2,000", "2", "0,0357", "0,0769"),
    0.60: ("1,8182", "0,5455", "1,7500", "0,4091", "0,4091", "1,000", "4,000", "4", "0,0077", "0,0484"),
    0.65: ("1,9512", "0,5122", "1,7500", "0,5671", "0,3841", "1,476", "5,905", "nenhum", "0,0109", "0,0974"),
    0.70: ("2,1053", "0,4737", "1,7500", "0,7500", "0,3553", "2,111", "8,444", "nenhum", "0,0097", "0,1083"),
    0.80: ("2,5000", "0,3750", "1,7500", "1,2188", "0,2813", "4,333", "17,33", "nenhum", "0,0050", "0,0705"),
    0.90: ("3,0769", "0,2308", "1,7500", "1,9038", "0,1731", "11,00", "44,00", "nenhum", "0,0014", "0,0214"),
}
COLUNAS_NOTA: tuple[str, ...] = ("y", "l_a", "w", "pi", "d", "r", "s", "n_estrela", "tau_inf", "tau_sup")
# Secao 5, segunda tabela: ideal do mediano, aliquota com expectativa de defesa, com a contraria.
TAXA_NOTA: dict[float, tuple[str, str, str]] = {
    0.30: ("0,0589", "0,0589", "0,0589"),
    0.40: ("0,0667", "0,0667", "0,0667"),
    0.50: ("0,0625", "0,0625", "0,0357"),
    0.60: ("0,0375", "0,0375", "0,0077"),
    0.65: ("0,1031", "0,0974", "0,0109"),
    0.70: ("0,5250", "0,1083", "0,0097"),
    0.80: ("0,6000", "0,0705", "0,0050"),
    0.90: ("0,6750", "0,0214", "0,0014"),
}
# Secao 4.3: razao entre as fronteiras com equipes de massa fixa, na ordem de A_GRID.
RAZAO_MASSA_NOTA: tuple[str, ...] = ("1,00", "0,75", "0,40", "0,16", "0,13", "0,12", "0,15", "0,35")
# Secao 4.4: a, aliquota, x, probabilidade de implementacao no equilibrio misto.
MISTO_NOTA: tuple[float, float, str, str] = (0.30, 0.05, "0,571", "0,47")
# Secao 5: limiares escritos e a folga Y - w_A em a_chi.
LIMIARES_NOTA: dict[str, str] = {"a_1": "0,3750", "a_2": "0,5000", "a_3": "0,5625",
                                 "a_chi": "0,6000", "a_m": "0,667"}
FOLGA_EM_A_CHI_NOTA: str = "0,068"
# Secao 5: extremos da fronteira superior (nome, posicao, tolerancia da posicao, valor).
EXTREMOS_NOTA: tuple[tuple[str, float, float, str], ...] = (
    ("primeiro pico", 4.0 / 9.0, 2e-3, "0,080"),
    ("vale", 0.6, 2e-3, "0,048"),
    ("segundo pico", 0.693, 2e-3, "0,1086"),
)


@dataclass
class Comparacao:
    """Uma comparacao entre a solucao numerica e uma referencia (formula fechada ou numero da nota)."""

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
    """Raiz de f com uma unica troca de sinal em [lo, hi]; exige f(lo) <= 0 <= f(hi)."""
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
    """Maximizador de f unimodal em [lo, hi]; para quando o intervalo encolhe a tol_rel da largura."""
    if hi <= lo:
        return lo
    limite = tol_rel * (hi - lo)
    razao = (math.sqrt(5.0) - 1.0) / 2.0
    x1 = hi - razao * (hi - lo)
    x2 = lo + razao * (hi - lo)
    f1, f2 = f(x1), f(x2)
    for _ in range(max_iter):
        if f1 < f2:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + razao * (hi - lo)
            f2 = f(x2)
        else:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - razao * (hi - lo)
            f1 = f(x1)
        if hi - lo < limite:
            break
    else:
        raise RuntimeError("secao aurea nao convergiu em max_iter iteracoes")
    return 0.5 * (lo + hi)


def maior_aliquota(indicador: Callable[[float], bool], passos: int = TAU_STEPS) -> float:
    """Maior aliquota em (0, 1] com indicador verdadeiro.

    Varre uma grade logaritmica, exige que o conjunto verdadeiro seja um intervalo
    inicial da grade (sem isso a nocao de fronteira nao se aplica) e refina a troca
    por bissecao. Devolve 0 se o indicador e falso em toda a grade.
    """
    grade = [TAU_PISO * (1.0 / TAU_PISO) ** (i / (passos - 1)) for i in range(passos)]
    valores = [indicador(tau) for tau in grade]
    if not any(valores):
        return 0.0
    ultimo = max(i for i, valor in enumerate(valores) if valor)
    if not all(valores[: ultimo + 1]):
        raise RuntimeError("o conjunto de aliquotas sustentadas nao e um intervalo inicial")
    if ultimo == passos - 1:
        return 1.0
    lo, hi = grade[ultimo], grade[ultimo + 1]
    while hi - lo > TOL_ROOT:
        meio = 0.5 * (lo + hi)
        if indicador(meio):
            lo = meio
        else:
            hi = meio
    return 0.5 * (lo + hi)


# ---------------------------------------------------------------------------
# Economia e barganha
# ---------------------------------------------------------------------------
def economia_numerica(a: float, alpha: float, chi: float) -> Economia:
    """Economia e barganha resolvidas a partir das primitivas.

    Mercado de trabalho: os servicos empregam (1 - alpha) Y e o setor A emprega
    (1 - a) alpha Y; a oferta total e 1. No desacordo todos os trabalhadores de A
    param e o proprietario escolhe o melhor entre parar a producao (fluxo nulo) e
    substituir todos ao custo chi por unidade. O premio salarial total maximiza o
    produto de Nash simetrico.
    """
    y_teto = 1.0 / (1.0 - alpha) + 1.0
    y = bissecao(lambda x: (1.0 - alpha) * x + (1.0 - a) * alpha * x - 1.0, 0.0, y_teto)
    l_a = (1.0 - a) * alpha * y
    sigma = alpha * y - l_a
    desacordo = max(0.0, sigma - (chi - 1.0) * l_a)
    ganho_total = sigma - desacordo
    premio = secao_aurea_max(lambda x: (ganho_total - x) * x, 0.0, ganho_total)
    w = 1.0 + premio / l_a
    eco: Economia = {"a": a, "alpha": alpha, "chi": chi, "y": y, "l_a": l_a,
                     "sigma": sigma, "w": w, "pi": sigma - premio}
    eco["d"] = perda_de_fluxo(eco, l_a)
    eco["r"] = eco["pi"] / eco["d"]
    return eco


def economia_fechada(a: float, alpha: float, chi: float) -> Economia:
    """Formulas fechadas da secao 3.1 da nota, nos dois regimes."""
    y = 1.0 / (1.0 - a * alpha)
    l_a = (1.0 - a) * alpha * y
    sigma = a * alpha * y
    if a <= (chi - 1.0) / chi:
        w = 1.0 + a / (2.0 * (1.0 - a))
        pi = sigma / 2.0
        d = sigma / 2.0
        r = 1.0
    else:
        w = (1.0 + chi) / 2.0
        pi = sigma - 0.5 * (chi - 1.0) * l_a
        d = 0.5 * (chi - 1.0) * l_a
        r = 2.0 * a / ((chi - 1.0) * (1.0 - a)) - 1.0
    return {"a": a, "alpha": alpha, "chi": chi, "y": y, "l_a": l_a, "sigma": sigma,
            "w": w, "pi": pi, "d": d, "r": r}


def perda_de_fluxo(eco: Economia, massa_parada: float) -> float:
    """Perda do proprietario por unidade de tempo com massa_parada de trabalhadores de A parada.

    Ele escolhe o melhor entre substituir os parados (paga chi no lugar de w por
    unidade) e parar a producao, caso em que nao recebe nem paga nada.
    """
    fluxo_substituindo = eco["pi"] - (eco["chi"] - eco["w"]) * massa_parada
    return eco["pi"] - max(0.0, fluxo_substituindo)


def oposicao(esforcos: Sequence[float], massa_equipe: float, eco: Economia) -> float:
    """Z: integral em [0, 1] da perda de fluxo, com cada equipe k parada em [0, e_k)."""
    total = 0.0
    anterior = 0.0
    paradas = len(esforcos)
    for esforco in sorted(esforcos):
        total += perda_de_fluxo(eco, paradas * massa_equipe) * (esforco - anterior)
        anterior = esforco
        paradas -= 1
    return total


def utilidade(tau: float, renda: float, y: float) -> float:
    """Renda liquida mais transferencia, com T = (tau - tau^2/2) Y."""
    return (1.0 - tau) * renda + (tau - 0.5 * tau * tau) * y


def interesse(tau: float, renda: float, y: float) -> float:
    """Ganho de um trabalhador com a aliquota tau em relacao a aliquota zero.

    E utilidade(tau) - utilidade(0), escrita sem cancelamento: tau (Y - renda) - tau^2 Y / 2.
    A diferenca direta das utilidades perde o sinal por arredondamento quando Y - renda e nulo.
    """
    return tau * (y - renda) - 0.5 * tau * tau * y


# ---------------------------------------------------------------------------
# Jogo politico
# ---------------------------------------------------------------------------
def esforco_minimo(tau: float, eco: Economia, massa_equipe: float,
                   outros: Sequence[float]) -> Optional[float]:
    """Menor esforco em [0, 1] com que uma equipe, dados os outros, leva Z ao ganho tau Pi.

    Devolve None se nem o esforco 1 basta.
    """
    ganho = tau * eco["pi"]

    def falta(esforco: float) -> float:
        """Oposicao menos o ganho do proprietario, com a equipe no esforco dado."""
        return oposicao([esforco, *outros], massa_equipe, eco) - ganho

    if falta(0.0) >= -FOLGA_VIAVEL:
        return 0.0
    falta_final = falta(1.0)
    if falta_final < -FOLGA_VIAVEL:
        return None
    if falta_final <= 0.0:
        return 1.0
    return bissecao(falta, 0.0, 1.0)


def defesa_compensa(tau: float, eco: Economia, c: float, massa_equipe: float) -> bool:
    """Uma unidade de decisao de massa massa_equipe, sozinha, prefere dissuadir a deixar implementar."""
    esforco = esforco_minimo(tau, eco, massa_equipe, [])
    if esforco is None:
        return False
    return interesse(tau, eco["w"], eco["y"]) >= 0.5 * c * esforco * esforco


def defesa_possivel_equipes(tau: float, eco: Economia, c: float, k: int) -> bool:
    """Condicao necessaria para existir equilibrio de defesa com k equipes.

    Esforco acima de sqrt(2 V / c) custa mais do que o interesse. Com todas as
    equipes nesse esforco (ou em 1, se menor), a oposicao tem de alcancar o ganho.
    E, por construcao, a mesma desigualdade do grupo unido.
    """
    valor = interesse(tau, eco["w"], eco["y"])
    if valor <= 0.0:
        return False
    teto = min(1.0, math.sqrt(2.0 * valor / c))
    return oposicao([teto] * k, eco["l_a"] / k, eco) >= tau * eco["pi"] - FOLGA_VIAVEL


def fronteira_fechada(eco: Economia, c: float, multiplo: float) -> float:
    """min{2 (Y - w) / (Y + c m^2), 1/m}, com m o esforco exigido por unidade de aliquota."""
    folga = eco["y"] - eco["w"]
    if folga <= 0.0:
        return 0.0
    return min(2.0 * folga / (eco["y"] + c * multiplo * multiplo), 1.0 / multiplo)


def s_fechado(eco: Economia, k: float) -> float:
    """s = Pi / delta pelas formulas da secao 4.2 da nota; k pode ser real (massa fixa)."""
    a, chi = eco["a"], eco["chi"]
    if a <= (chi - 1.0) / chi:
        return k * a / (2.0 * (chi - 1.0) * (1.0 - a) - a)
    return k * eco["r"]


def fronteiras_fechadas(eco: Economia, c: float, k: int, massa_fixa: float) -> dict[str, float]:
    """Fronteiras pelas formulas das secoes 3.2 e 4.3 da nota."""
    unida = fronteira_fechada(eco, c, eco["r"])
    k_massa = eco["l_a"] / min(massa_fixa, eco["l_a"])
    return {
        "unida": unida,
        "sup_necessaria": unida,
        "sup_equipes": unida,
        "inf_equipes": fronteira_fechada(eco, c, max(1.0, s_fechado(eco, k))),
        "inf_massa": fronteira_fechada(eco, c, max(1.0, s_fechado(eco, k_massa))),
    }


def n_estrela_numerico(eco: Economia, k: int) -> Optional[int]:
    """Menor numero de equipes paradas com que o proprietario prefere (fracamente) parar a producao.

    Com n equipes paradas ele para se substituir nao rende fluxo positivo, isto e, se
    Pi <= n delta. A folga da leitura fraca e medida em unidades de s = Pi / delta.
    """
    delta = (eco["chi"] - eco["w"]) * eco["l_a"] / k
    for n in range(1, k + 1):
        if eco["pi"] / delta <= n + FOLGA_LIMIAR:
            return n
    return None


def n_estrela_fechado(eco: Economia, k: int) -> Optional[int]:
    """Teto de s, ou None quando s > K (nem todas juntas fazem o proprietario parar)."""
    s = s_fechado(eco, k)
    if s > k + FOLGA_LIMIAR:
        return None
    return max(1, math.ceil(s - FOLGA_LIMIAR))


def aliquota_ideal_numerica(renda: float, y: float) -> float:
    """Aliquota preferida por quem tem a renda dada (utilidade concava em tau)."""
    return secao_aurea_max(lambda tau: utilidade(tau, renda, y), 0.0, 1.0)


def renda_do_mediano(eco: Economia) -> tuple[str, float]:
    """Grupo e renda do eleitor mediano: trabalhador de A se L_A > 1/2, de servicos caso contrario."""
    if eco["l_a"] > 0.5:
        return "A", eco["w"]
    return "serviços", 1.0


# ---------------------------------------------------------------------------
# Equilibrios do jogo das equipes
# ---------------------------------------------------------------------------
def e_equilibrio(perfil: Sequence[float], tau: float, eco: Economia, c: float,
                 massa_equipe: float) -> bool:
    """Testa se o perfil de esforcos e equilibrio de Nash em estrategias puras.

    Como Z e nao decrescente em cada esforco, os melhores desvios de uma equipe sao
    o esforco nulo e o menor esforco que garante a retirada da restricao.
    """
    ganho = tau * eco["pi"]
    valor = interesse(tau, eco["w"], eco["y"])
    retirada = oposicao(perfil, massa_equipe, eco) >= ganho - FOLGA_VIAVEL
    for i, esforco in enumerate(perfil):
        outros = [*perfil[:i], *perfil[i + 1:]]
        atual = (valor if retirada else 0.0) - 0.5 * c * esforco * esforco
        retirada_sem = oposicao([0.0, *outros], massa_equipe, eco) >= ganho - FOLGA_VIAVEL
        melhor = valor if retirada_sem else 0.0
        minimo = esforco_minimo(tau, eco, massa_equipe, outros)
        if minimo is not None:
            melhor = max(melhor, valor - 0.5 * c * minimo * minimo)
        if melhor > atual + TOL_PAYOFF:
            return False
    return True


def esforco_comum(tau: float, eco: Economia, massa_equipe: float, ativas: int) -> Optional[float]:
    """Esforco igual com que `ativas` equipes, juntas, levam Z exatamente ao ganho; None se inviavel."""
    ganho = tau * eco["pi"]

    def falta(esforco: float) -> float:
        """Oposicao menos o ganho do proprietario, com as equipes ativas no esforco dado."""
        return oposicao([esforco] * ativas, massa_equipe, eco) - ganho

    falta_final = falta(1.0)
    if falta_final < -FOLGA_VIAVEL:
        return None
    if falta_final <= 0.0:
        return 1.0
    return bissecao(falta, 0.0, 1.0)


def ativas_em_equilibrio_numerico(tau: float, eco: Economia, c: float, k: int) -> set[int]:
    """Numeros j para os quais 'j equipes com o mesmo esforco, as demais em zero' e equilibrio de defesa."""
    massa = eco["l_a"] / k
    aprovados: set[int] = set()
    for j in range(1, k + 1):
        esforco = esforco_comum(tau, eco, massa, j)
        if esforco is None:
            continue
        perfil = [esforco] * j + [0.0] * (k - j)
        if e_equilibrio(perfil, tau, eco, c, massa):
            aprovados.add(j)
    return aprovados


def existe_defesa_equipes(tau: float, eco: Economia, c: float, k: int) -> bool:
    """Algum perfil com j equipes de esforco igual passa no teste de Nash como equilibrio de defesa.

    Exige interesse positivo: sem isso, a folga TOL_PAYOFF aprovaria perfis de custo
    infimo quando o grupo nao ganha nada com as eleicoes.
    """
    if interesse(tau, eco["w"], eco["y"]) <= 0.0:
        return False
    return bool(ativas_em_equilibrio_numerico(tau, eco, c, k))


def ativas_em_equilibrio_fechado(tau: float, eco: Economia, c: float, k: int) -> set[int]:
    """O mesmo conjunto pela secao 4.3 da nota: j <= min{K, n*}, esforco viavel e nao maior que sqrt(2 V / c)."""
    valor = tau * (eco["y"] - eco["w"]) - 0.5 * tau * tau * eco["y"]
    delta = (eco["chi"] - eco["w"]) * eco["l_a"] / k
    n_estrela = n_estrela_fechado(eco, k)
    limite = k if n_estrela is None else min(k, n_estrela)
    aprovados: set[int] = set()
    for j in range(1, limite + 1):
        esforco = tau * eco["pi"] / min(j * delta, eco["pi"])
        if esforco <= 1.0 and valor >= 0.5 * c * esforco * esforco:
            aprovados.add(j)
    return aprovados


def fronteiras_numericas(eco: Economia, c: float, k: int, massa_fixa: float) -> dict[str, float]:
    """Fronteiras por varredura e bissecao, sem formula fechada.

    'sup_equipes' vem do teste de Nash (existe perfil de defesa em equilibrio);
    'sup_necessaria' vem da condicao necessaria, igual por construcao a do grupo unido.
    """
    l_a = eco["l_a"]
    return {
        "unida": maior_aliquota(lambda tau: defesa_compensa(tau, eco, c, l_a)),
        "sup_necessaria": maior_aliquota(lambda tau: defesa_possivel_equipes(tau, eco, c, k)),
        "sup_equipes": maior_aliquota(lambda tau: existe_defesa_equipes(tau, eco, c, k), TAU_STEPS_NASH),
        "inf_equipes": maior_aliquota(lambda tau: defesa_compensa(tau, eco, c, l_a / k)),
        "inf_massa": maior_aliquota(lambda tau: defesa_compensa(tau, eco, c, min(massa_fixa, l_a))),
    }


def misto_numerico(tau: float, eco: Economia, c: float, k: int) -> Optional[tuple[float, float, float]]:
    """Equilibrio misto simetrico em que cada equipe dissuade sozinha com probabilidade 1 - q.

    Devolve (q^(k-1), probabilidade de implementacao q^k, maior ganho de desvio para
    um esforco puro da grade), ou None se dissuadir sozinha nao compensa ou e inviavel.
    """
    massa = eco["l_a"] / k
    valor = interesse(tau, eco["w"], eco["y"])
    sozinha = esforco_minimo(tau, eco, massa, [])
    if sozinha is None or valor <= 0.0:
        return None
    custo = 0.5 * c * sozinha * sozinha
    if custo >= valor:
        return None
    # Indiferenca entre nao agir, com ganho V (1 - q^(k-1)), e agir, com ganho V - custo.
    q = bissecao(lambda p: valor * p ** (k - 1) - custo, 0.0, 1.0)
    ganho = tau * eco["pi"]
    equilibrio = valor - custo
    maior_desvio = -math.inf
    for passo in range(PASSOS_DESVIO + 1):
        esforco = passo / PASSOS_DESVIO
        esperado = -0.5 * c * esforco * esforco
        for agem in range(k):
            prob = math.comb(k - 1, agem) * (1.0 - q) ** agem * q ** (k - 1 - agem)
            perfil = [esforco] + [sozinha] * agem
            if oposicao(perfil, massa, eco) >= ganho - FOLGA_VIAVEL:
                esperado += prob * valor
        maior_desvio = max(maior_desvio, esperado - equilibrio)
    return q ** (k - 1), q ** k, maior_desvio


def misto_fechado(tau: float, eco: Economia, c: float, k: int) -> tuple[float, float]:
    """x e x^(K/(K-1)) da secao 4.4 da nota."""
    multiplo = max(1.0, s_fechado(eco, k))
    x = c * multiplo * multiplo * tau / (2.0 * (eco["y"] - eco["w"]) - tau * eco["y"])
    return x, x ** (k / (k - 1.0))


# ---------------------------------------------------------------------------
# Limiares
# ---------------------------------------------------------------------------
def folga_de_interesse(a: float, alpha: float, chi: float) -> float:
    """Y - w_A na economia numerica: positivo quando o grupo A quer redistribuicao."""
    eco = economia_numerica(a, alpha, chi)
    return eco["y"] - eco["w"]


def limiares_numericos(alpha: float, chi: float, k: int) -> dict[str, float]:
    """a_chi, a_n para n < K, a_m e o maximo da oposicao maxima, por bissecao e secao aurea.

    a_K nao entra: Pi - K delta = Sigma - (chi - 1) L_A para qualquer premio, de modo que a
    funcao cuja raiz define a_K e a mesma que define a_chi.
    """
    def substituir_todos(a: float) -> float:
        """Fluxo do proprietario se substituir todos: positivo no regime de substituicao."""
        eco = economia_numerica(a, alpha, chi)
        return eco["sigma"] - (chi - 1.0) * eco["l_a"]

    def folga_ao_substituir(a: float, n: int) -> float:
        """Fluxo do proprietario se substituir n equipes paradas."""
        eco = economia_numerica(a, alpha, chi)
        return eco["pi"] - (chi - eco["w"]) * n * eco["l_a"] / k

    limiares = {"a_chi": bissecao(substituir_todos, 1e-6, 1.0 - 1e-6)}
    for n in range(1, k):
        limiares[f"a_{n}"] = bissecao(lambda a, n=n: folga_ao_substituir(a, n), 1e-6, 1.0 - 1e-6)
    limiares["a_m"] = bissecao(lambda a: 0.5 - economia_numerica(a, alpha, chi)["l_a"], 1e-6, 1.0 - 1e-6)
    a_pico = secao_aurea_max(lambda a: economia_numerica(a, alpha, chi)["d"], 0.01, 0.99)
    limiares["a_pico_d"] = a_pico
    limiares["d_max"] = economia_numerica(a_pico, alpha, chi)["d"]
    return limiares


def limiares_fechados(alpha: float, chi: float, k: int) -> dict[str, float]:
    """Os mesmos limiares pelas formulas das secoes 3.1, 4.2 e 5 da nota."""
    limiares = {"a_chi": (chi - 1.0) / chi}
    for n in range(1, k):
        limiares[f"a_{n}"] = 2.0 * n * (chi - 1.0) / (k + n * (2.0 * chi - 1.0))
    limiares["a_m"] = (2.0 * alpha - 1.0) / alpha
    limiares["a_pico_d"] = (chi - 1.0) / chi
    limiares["d_max"] = (chi - 1.0) * alpha / (2.0 * (chi - alpha * (chi - 1.0)))
    return limiares


# ---------------------------------------------------------------------------
# Registro e formatacao
# ---------------------------------------------------------------------------
def conferir(nome: str, numerico: float, referencia: float, tol: float, tipo: str,
             registro: list[Comparacao]) -> None:
    """Registra |numerico - referencia|, relativo a max(1, |referencia|), contra a tolerancia."""
    erro = abs(numerico - referencia) / max(1.0, abs(referencia))
    registro.append(Comparacao(nome, erro, tol, tipo, erro <= tol))


def conferir_fronteira(nome: str, numerico: float, fechado: float, tipo: str,
                       registro: list[Comparacao]) -> None:
    """Registra uma fronteira: erro relativo ao valor fechado, ou absoluto quando ele e nulo.

    Fronteiras nulas (grupo sem interesse) comparam zero com zero e recebem tipo proprio.
    """
    if fechado <= TAU_MINIMO:
        erro = abs(numerico - fechado)
        registro.append(Comparacao(nome, erro, TOL_COMPARE, "fronteira nula", erro <= TOL_COMPARE))
        return
    erro = abs(numerico - fechado) / fechado
    registro.append(Comparacao(nome, erro, TOL_FRONTEIRA_REL, tipo, erro <= TOL_FRONTEIRA_REL))


def conferir_logico(nome: str, condicao: bool, tipo: str, registro: list[Comparacao]) -> None:
    """Registra uma checagem de verdadeiro ou falso (erro 0 ou 1, tolerancia 0,5)."""
    registro.append(Comparacao(nome, 0.0 if condicao else 1.0, 0.5, tipo, condicao))


def conferir_nota(nome: str, valor: float, escrito: str, registro: list[Comparacao]) -> None:
    """Compara um valor com o numero escrito a mao na nota, com a tolerancia do arredondamento.

    A tolerancia e 0,51 unidade da ultima casa escrita, para absorver metades exatas.
    """
    casas = len(escrito.split(",")[1]) if "," in escrito else 0
    referencia = float(escrito.replace(",", "."))
    tol = 0.51 * 10.0 ** (-casas)
    erro = abs(valor - referencia)
    registro.append(Comparacao(f"nota: {nome}", erro, tol, "nota", erro <= tol))


def fmt(x: Optional[float], casas: int = 4) -> str:
    """Numero com virgula decimal; 'nenhum' para None e 'n.d.' para valor indefinido."""
    if x is None:
        return "nenhum"
    if math.isnan(x):
        return "n.d."
    return f"{x:.{casas}f}".replace(".", ",")


def tabela(cabecalho: Sequence[str], linhas: Sequence[Sequence[str]]) -> list[str]:
    """Tabela em Markdown."""
    saida = ["| " + " | ".join(cabecalho) + " |", "|" + "---|" * len(cabecalho)]
    saida.extend("| " + " | ".join(linha) + " |" for linha in linhas)
    return saida


# ---------------------------------------------------------------------------
# Analise por cenario
# ---------------------------------------------------------------------------
def analisar_limiares(cen: Cenario, registro: list[Comparacao], chi_novo: bool,
                      chi_k_novo: bool) -> list[str]:
    """Limiares e interesse do grupo A; o que so depende de chi e conferido uma vez por chi."""
    marca = f"chi={cen.chi}, c={cen.c}, K={cen.k}"
    lim_num = limiares_numericos(ALPHA, cen.chi, cen.k)
    lim_fec = limiares_fechados(ALPHA, cen.chi, cen.k)
    for chave, valor in lim_fec.items():
        depende_de_k = chave.startswith("a_") and chave[2:].isdigit()
        if (depende_de_k and chi_k_novo) or (not depende_de_k and chi_novo):
            conferir(f"{marca}: limiar {chave}", lim_num[chave], valor, TOL_COMPARE, "limiar", registro)
    texto = ["Limiares (numérico): " + "; ".join(
        f"{chave} = {fmt(lim_num[chave])}" for chave in lim_fec) + "."]

    if cen.confere_nota:
        for chave, escrito in LIMIARES_NOTA.items():
            conferir_nota(f"limiar {chave}", lim_num[chave], escrito, registro)
        conferir_nota("Y - w_A em a_chi", folga_de_interesse(lim_num["a_chi"], ALPHA, cen.chi),
                      FOLGA_EM_A_CHI_NOTA, registro)

    grade_fina = [i / 1000.0 for i in range(1, 1000)]
    menor_folga = min(folga_de_interesse(a, ALPHA, cen.chi) for a in grade_fina)
    if cen.chi < ALPHA / (1.0 - ALPHA):
        if chi_novo:
            conferir_logico(f"{marca}: Y > w_A em toda a grade de a (chi < alpha/(1-alpha))",
                            menor_folga > 0.0, "interesse", registro)
        texto.append(f"Menor valor de $Y - w_A$ na grade de $a$: {fmt(menor_folga, 5)} "
                     "(positivo: o grupo mantém o interesse).")
    else:
        a_0 = bissecao(lambda a: -folga_de_interesse(a, ALPHA, cen.chi), 0.01, lim_num["a_chi"])
        a_volta = bissecao(lambda a: folga_de_interesse(a, ALPHA, cen.chi), lim_num["a_chi"], 0.999)
        if chi_novo:
            conferir(f"{marca}: a_0 (perde o interesse)", a_0, (2.0 * ALPHA - 1.0) / ALPHA,
                     TOL_COMPARE, "interesse", registro)
            conferir(f"{marca}: a' (interesse volta)", a_volta,
                     (cen.chi - 1.0) / (ALPHA * (cen.chi + 1.0)), TOL_COMPARE, "interesse", registro)
            conferir_logico(f"{marca}: Y < w_A em algum ponto (chi >= alpha/(1-alpha))",
                            menor_folga < 0.0, "interesse", registro)
        texto.append(f"O grupo perde o interesse em $a_0 = {fmt(a_0)}$ e o recupera em "
                     f"$a' = {fmt(a_volta)}$.")
    texto.append("")
    return texto


def analisar_painel(cen: Cenario, registro: list[Comparacao], chi_novo: bool) -> list[str]:
    """Economia, barganha, fronteiras e aliquotas em A_GRID; devolve as tabelas do cenario."""
    marca = f"chi={cen.chi}, c={cen.c}, K={cen.k}"
    linhas_painel: list[list[str]] = []
    linhas_taxa: list[list[str]] = []
    for indice, a in enumerate(A_GRID):
        num = economia_numerica(a, ALPHA, cen.chi)
        fec = economia_fechada(a, ALPHA, cen.chi)
        if chi_novo:
            for chave in ("y", "l_a", "sigma"):
                conferir(f"{marca}, a={a}: {chave}", num[chave], fec[chave], TOL_EXATA, "economia", registro)
            for chave in ("w", "pi", "d", "r"):
                conferir(f"{marca}, a={a}: {chave}", num[chave], fec[chave], TOL_COMPARE, "barganha", registro)

        f_num = fronteiras_numericas(num, cen.c, cen.k, MASSA_FIXA)
        f_fec = fronteiras_fechadas(fec, cen.c, cen.k, MASSA_FIXA)
        for chave, valor in f_fec.items():
            tipo = "fronteira: condição necessária" if chave == "sup_necessaria" else "fronteira"
            conferir_fronteira(f"{marca}, a={a}: fronteira {chave}", f_num[chave], valor, tipo, registro)

        n_num = n_estrela_numerico(num, cen.k)
        conferir_logico(f"{marca}, a={a}: n*", n_num == n_estrela_fechado(fec, cen.k), "n*", registro)
        s_num = num["pi"] / ((cen.chi - num["w"]) * num["l_a"] / cen.k)
        conferir(f"{marca}, a={a}: s", s_num, s_fechado(fec, cen.k), TOL_COMPARE, "barganha", registro)

        grupo, renda = renda_do_mediano(num)
        ideal_num = aliquota_ideal_numerica(renda, num["y"])
        if chi_novo:
            renda_fec = fec["w"] if fec["l_a"] > 0.5 else 1.0
            conferir(f"{marca}, a={a}: ideal do mediano", ideal_num,
                     max(0.0, 1.0 - renda_fec / fec["y"]), TOL_COMPARE, "aliquota", registro)
        taxa_defesa = min(ideal_num, f_num["unida"])
        taxa_contraria = min(ideal_num, f_num["inf_equipes"])
        razao_massa = f_num["inf_massa"] / f_num["unida"] if f_num["unida"] > TAU_MINIMO else math.nan

        if cen.confere_nota:
            valores = {"y": num["y"], "l_a": num["l_a"], "w": num["w"], "pi": num["pi"],
                       "d": num["d"], "r": num["r"], "s": s_num,
                       "tau_inf": f_num["inf_equipes"], "tau_sup": f_num["unida"]}
            for coluna, escrito in zip(COLUNAS_NOTA, TABELA_NOTA[a]):
                if coluna == "n_estrela":
                    esperado = None if escrito == "nenhum" else int(escrito)
                    conferir_logico(f"nota: a={a}, n*", n_num == esperado, "nota", registro)
                else:
                    conferir_nota(f"a={a}, {coluna}", valores[coluna], escrito, registro)
            for nome, valor, escrito in zip(("ideal do mediano", "aliquota com defesa", "aliquota contraria"),
                                            (ideal_num, taxa_defesa, taxa_contraria), TAXA_NOTA[a]):
                conferir_nota(f"a={a}, {nome}", valor, escrito, registro)
            conferir_nota(f"a={a}, razao com massa fixa", razao_massa, RAZAO_MASSA_NOTA[indice], registro)
            # Secao 5 da nota: os tetos de viabilidade nao restringem em nenhuma linha.
            conferir_logico(f"nota: a={a}, teto de viabilidade nao restringe a fronteira superior",
                            num["r"] * f_num["unida"] < 1.0 - TOL_COMPARE, "nota", registro)
            conferir_logico(f"nota: a={a}, teto de viabilidade nao restringe a fronteira inferior",
                            max(1.0, s_num) * f_num["inf_equipes"] < 1.0 - TOL_COMPARE, "nota", registro)

        linhas_painel.append([fmt(a, 2), fmt(num["y"]), fmt(num["l_a"]), fmt(num["w"]), fmt(num["pi"]),
                              fmt(num["d"]), fmt(num["r"], 3), fmt(s_num, 3),
                              "nenhum" if n_num is None else str(n_num),
                              fmt(f_num["inf_equipes"]), fmt(f_num["unida"]), fmt(f_num["sup_equipes"]),
                              fmt(razao_massa, 2)])
        linhas_taxa.append([fmt(a, 2), grupo, fmt(ideal_num), fmt(taxa_defesa), fmt(taxa_contraria)])

    if not cen.no_painel:
        return []
    texto = tabela(("$a$", "$Y$", "$L_A$", "$w_A$", "$\\Pi$", "$D$", "$r$", "$s$", "$n^*$",
                    "$\\underline\\tau$", "$\\bar\\tau$ (grupo unido)",
                    "$\\bar\\tau$ (equipes, teste de Nash)", "razão, massa fixa"), linhas_painel)
    texto.append("")
    texto.extend(tabela(("$a$", "Mediano", "Ideal do mediano", "Com expectativa de defesa",
                         "Com expectativa contrária"), linhas_taxa))
    texto.append("")
    return texto


def analisar_perfis(cen: Cenario, registro: list[Comparacao]) -> list[str]:
    """Testes de Nash perfil a perfil e equilibrio misto em A_GRID_PERFIS."""
    marca = f"chi={cen.chi}, c={cen.c}, K={cen.k}"
    pontos = 0
    pulados: list[str] = []
    divergencias: list[str] = []
    linhas_misto: list[list[str]] = []
    for a in A_GRID_PERFIS:
        num = economia_numerica(a, ALPHA, cen.chi)
        fec = economia_fechada(a, ALPHA, cen.chi)
        fronteira = fronteira_fechada(fec, cen.c, fec["r"])
        if fronteira <= TAU_MINIMO:
            pulados.append(fmt(a, 2))
            continue
        for fracao in FRACOES_TAU:
            tau = fracao * fronteira
            achado = ativas_em_equilibrio_numerico(tau, num, cen.c, cen.k)
            previsto = ativas_em_equilibrio_fechado(tau, fec, cen.c, cen.k)
            pontos += 1
            if achado != previsto:
                divergencias.append(f"a={a}, tau={tau:.6f}: numérico {sorted(achado)}, "
                                    f"fórmula {sorted(previsto)}")
            conferir_logico(f"{marca}, a={a}, tau={fracao} tau_sup: perfis de defesa em equilibrio",
                            achado == previsto, "perfil", registro)
            if fracao > 1.0:
                conferir_logico(f"{marca}, a={a}: nenhum perfil de defesa acima da fronteira superior",
                                not achado, "perfil", registro)
            else:
                conferir_logico(f"{marca}, a={a}, tau={fracao} tau_sup: existe perfil de defesa",
                                bool(achado), "perfil", registro)

        inferior = fronteira_fechada(fec, cen.c, max(1.0, s_fechado(fec, cen.k)))
        massa = num["l_a"] / cen.k
        abaixo, acima = FRACOES_INFERIOR
        conferir_logico(f"{marca}, a={a}: sem esforco nao e equilibrio em {abaixo} tau_inf",
                        not e_equilibrio([0.0] * cen.k, abaixo * inferior, num, cen.c, massa),
                        "perfil", registro)
        conferir_logico(f"{marca}, a={a}: sem esforco e equilibrio em {acima} tau_inf",
                        e_equilibrio([0.0] * cen.k, acima * inferior, num, cen.c, massa),
                        "perfil", registro)

        tau_misto = 0.5 * inferior
        misto = misto_numerico(tau_misto, num, cen.c, cen.k)
        conferir_logico(f"{marca}, a={a}: equilibrio misto existe abaixo da fronteira inferior",
                        misto is not None, "misto", registro)
        if misto is not None:
            x_num, prob_num, desvio = misto
            x_fec, prob_fec = misto_fechado(tau_misto, fec, cen.c, cen.k)
            conferir(f"{marca}, a={a}: misto, x", x_num, x_fec, TOL_FRONTEIRA_REL, "misto", registro)
            conferir(f"{marca}, a={a}: misto, probabilidade", prob_num, prob_fec, TOL_FRONTEIRA_REL,
                     "misto", registro)
            conferir_logico(f"{marca}, a={a}: misto sem desvio puro lucrativo", desvio <= TOL_PAYOFF,
                            "misto: desvios", registro)
            linhas_misto.append([fmt(a, 2), fmt(tau_misto, 5), fmt(x_num, 4), fmt(prob_num, 4)])

    texto = [f"Perfis de defesa testados por melhor resposta em {pontos} pares ($a$, $\\tau$); "
             f"divergências em relação à seção 4.3 da nota: {len(divergencias)}."]
    texto.extend(f"- {item}" for item in divergencias)
    if pulados:
        texto.append("Pontos de $a$ pulados nesses testes, porque a fronteira superior é nula: "
                     + "; ".join(pulados) + ".")
    texto.append("")
    if cen.no_painel and linhas_misto:
        texto.append("Equilíbrio misto simétrico em $\\tau = \\underline\\tau/2$:")
        texto.append("")
        texto.extend(tabela(("$a$", "$\\tau$", "$x$", "Prob. de implementação"), linhas_misto))
        texto.append("")
    return texto


def analisar_cenario(cen: Cenario, registro: list[Comparacao], chi_novo: bool,
                     chi_k_novo: bool) -> list[str]:
    """Roda todas as comparacoes de um cenario e devolve o bloco de texto correspondente."""
    texto = [f"## Cenário: {cen.rotulo} ($\\chi = {fmt(cen.chi, 2)}$, $c = {fmt(cen.c, 2)}$, "
             f"$K = {cen.k}$)", ""]
    texto.extend(analisar_limiares(cen, registro, chi_novo, chi_k_novo))
    texto.extend(analisar_painel(cen, registro, chi_novo))
    texto.extend(analisar_perfis(cen, registro))
    return texto


def conferir_misto_da_nota(registro: list[Comparacao]) -> list[str]:
    """Confere o exemplo de equilibrio misto da secao 4.4 da nota."""
    a, tau, x_escrito, prob_escrita = MISTO_NOTA
    cen = next(item for item in CENARIOS if item.confere_nota)
    misto = misto_numerico(tau, economia_numerica(a, ALPHA, cen.chi), cen.c, cen.k)
    if misto is None:
        conferir_logico("nota: equilibrio misto da secao 4.4 existe", False, "nota", registro)
        return ["Equilíbrio misto da seção 4.4 da nota: não encontrado."]
    conferir_nota(f"misto em a={a}, tau={tau}, x", misto[0], x_escrito, registro)
    conferir_nota(f"misto em a={a}, tau={tau}, probabilidade", misto[1], prob_escrita, registro)
    return [f"Equilíbrio misto da seção 4.4 da nota ($a = {fmt(a, 2)}$, $\\tau = {fmt(tau, 2)}$): "
            f"$x = {fmt(misto[0])}$, probabilidade de implementação {fmt(misto[1])}."]


def conferir_extremos_da_nota(registro: list[Comparacao]) -> list[str]:
    """Localiza os picos e o vale da fronteira superior no painel da nota e compara com a secao 5."""
    cen = next(item for item in CENARIOS if item.confere_nota)

    def fronteira(a: float) -> float:
        """Fronteira do grupo unido no grau de automacao a."""
        eco = economia_numerica(a, ALPHA, cen.chi)
        return maior_aliquota(lambda tau: defesa_compensa(tau, eco, cen.c, eco["l_a"]))

    grade = [0.02 * i for i in range(1, 50)]
    valores = [fronteira(a) for a in grade]
    maximos = [i for i in range(1, len(grade) - 1)
               if valores[i] > valores[i - 1] and valores[i] >= valores[i + 1]]
    minimos = [i for i in range(1, len(grade) - 1)
               if valores[i] < valores[i - 1] and valores[i] <= valores[i + 1]]
    conferir_logico("nota: a fronteira superior tem dois maximos locais na grade", len(maximos) == 2,
                    "nota", registro)
    conferir_logico("nota: a fronteira superior tem um minimo local interior na grade",
                    len(minimos) == 1, "nota", registro)
    texto = [f"Extremos locais da fronteira superior na grade de passo 0,02: {len(maximos)} máximos, "
             f"{len(minimos)} mínimo interior."]
    if len(maximos) != 2 or len(minimos) != 1:
        return texto
    achados = (
        secao_aurea_max(fronteira, grade[maximos[0] - 1], grade[maximos[0] + 1]),
        secao_aurea_max(lambda a: -fronteira(a), grade[minimos[0] - 1], grade[minimos[0] + 1]),
        secao_aurea_max(fronteira, grade[maximos[1] - 1], grade[maximos[1] + 1]),
    )
    for (nome, posicao, tol_posicao, escrito), achado in zip(EXTREMOS_NOTA, achados):
        valor = fronteira(achado)
        erro = abs(achado - posicao)
        registro.append(Comparacao(f"nota: {nome}, posicao", erro, tol_posicao, "nota", erro <= tol_posicao))
        conferir_nota(f"{nome}, valor", valor, escrito, registro)
        texto.append(f"- {nome}: $a = {fmt(achado)}$, $\\bar\\tau = {fmt(valor, 5)}$.")
    return texto


# ---------------------------------------------------------------------------
# Execucao
# ---------------------------------------------------------------------------
def validar_parametros() -> None:
    """Recusa parametros fora do dominio em que as formulas e as bissecoes valem."""
    if not 0.5 < ALPHA < 1.0:
        raise ValueError("ALPHA deve estar em (1/2, 1): o mediano precisa poder ser do grupo A")
    if sum(cen.confere_nota for cen in CENARIOS) != 1:
        raise ValueError("exatamente um cenario deve conferir a nota")
    for cen in CENARIOS:
        if cen.chi <= 1.0 or cen.c <= 0.0 or cen.k < 2:
            raise ValueError(f"cenario '{cen.rotulo}': exige chi > 1, c > 0 e K >= 2")
        if cen.chi >= (1.0 + ALPHA) / (1.0 - ALPHA):
            raise ValueError(f"cenario '{cen.rotulo}': com chi >= (1+alpha)/(1-alpha) o interesse nao volta")


def protegido(nome: str, bloco: Callable[[], list[str]], registro: list[Comparacao]) -> list[str]:
    """Roda um bloco de analise; uma excecao vira falha registrada e o relatorio segue."""
    try:
        return bloco()
    except (RuntimeError, ValueError) as erro:
        conferir_logico(f"{nome}: abortado ({erro})", False, "execução", registro)
        return [f"{nome}: abortado por exceção: {erro}", ""]


def cabecalho(registro: list[Comparacao]) -> list[str]:
    """Titulo, parametros, alcance das comparacoes e resumo por tipo."""
    falhas = [item for item in registro if not item.ok]
    linhas_resumo = []
    for tipo in sorted({item.tipo for item in registro}):
        do_tipo = [item for item in registro if item.tipo == tipo]
        erros = [item.erro for item in do_tipo if not math.isnan(item.erro)]
        linhas_resumo.append([tipo, str(len(do_tipo)), str(sum(not item.ok for item in do_tipo)),
                              f"{max(erros):.2e}" if erros else "n.d.",
                              f"{max(item.tol for item in do_tipo):.2e}"])
    texto = [
        "# Verificação numérica: substituição por IA e divisão em equipes (passos 1 e 2)",
        "",
        "**Data**: 2026-12-14",
        "**Script**: `model/verificar_exemplo_substituicao_e_divisao.py` "
        "(comando: `python3 -I model/verificar_exemplo_substituicao_e_divisao.py`)",
        "**Nota conferida**: `model/exemplo_substituicao_e_divisao.md`",
        f"**Parâmetros**: $\\alpha = {fmt(ALPHA, 2)}$; massa fixa $m = {fmt(MASSA_FIXA, 4)}$; grade de "
        f"alíquotas logarítmica de {TAU_PISO:.0e} a 1 com {TAU_STEPS} pontos ({TAU_STEPS_NASH} na "
        "varredura com teste de Nash), refinada por bisseção.",
        f"**Tolerâncias**: {TOL_EXATA:.0e} (só bisseção); {TOL_COMPARE:.0e} (dependem da seção áurea); "
        f"{TOL_FRONTEIRA_REL:.0e} (fronteiras, erro relativo ao valor; equilíbrio misto, erro absoluto); "
        "números da nota: 0,51 unidade da última casa escrita.",
        "",
        "Cada grandeza é obtida das primitivas por método numérico (bisseção, seção áurea, varredura de "
        "alíquotas, teste de melhor resposta) e comparada com a fórmula fechada da nota. No painel da "
        "nota, os números também são comparados com os feitos à mão. Os testes perfil a perfil usam uma "
        "grade de $a$ fora dos limiares $a_n$.",
        "",
        "## Alcance das comparações",
        "",
        "- Economia, salário, lucro, $D$, $r$, $a_\\chi$, $a_m$, máximo de $D$, interesse e ideal do "
        "mediano não dependem de $c$ nem de $K$: são conferidos uma vez por valor de $\\chi$. Os limiares "
        "$a_n$ são conferidos uma vez por par ($\\chi$, $K$). $s$ e $n^*$ são conferidos em todos os "
        "cenários, e os do cenário de tetos de viabilidade repetem os do painel da nota.",
        "- $a_K$ não é comparado em separado: a função cuja raiz o define é a mesma de $a_\\chi$.",
        "- Tipo \"fronteira: condição necessária\": coincide por construção com a condição do grupo "
        "unido. A fronteira superior do jogo das equipes é conferida pelo tipo \"fronteira\" na chave "
        "`sup_equipes`, obtida do teste de Nash sobre perfis com $j$ equipes de esforço igual.",
        "- Tipo \"fronteira nula\": zero contra zero, nos pontos em que o grupo não tem interesse.",
        "- Tipo \"misto: desvios\": passa por construção, salvo erro nos pesos binomiais ou na integral "
        "da oposição.",
        "- Tipo \"perfil\": cobre perfis com $j$ equipes de esforço igual e o perfil sem esforço; perfis "
        "de defesa com esforços diferentes não são testados.",
        "- A coluna \"Maior erro\" do resumo é relativa ao valor no tipo \"fronteira\"; nos demais tipos "
        "de fórmula é dividida por $\\max\\{1, |\\text{referência}|\\}$, isto é, absoluta para grandezas "
        "menores que 1; é absoluta no tipo \"nota\" e vale 0 ou 1 nas checagens lógicas.",
        "",
        "## Resumo",
        "",
        f"Comparações: {len(registro)}. Falhas: {len(falhas)}.",
        "",
    ]
    texto.extend(tabela(("Tipo", "Comparações", "Falhas", "Maior erro", "Maior tolerância"), linhas_resumo))
    texto.append("")
    if falhas:
        texto.append("### Falhas")
        texto.append("")
        texto.extend(f"- {item.nome}: erro {item.erro:.3e}, tolerância {item.tol:.1e} ({item.tipo})"
                     for item in falhas)
        texto.append("")
    return texto


def rodar() -> int:
    """Roda todos os cenarios, grava o relatorio e devolve o numero de comparacoes que falharam."""
    validar_parametros()
    registro: list[Comparacao] = []
    corpo: list[str] = []
    chis_vistos: set[float] = set()
    pares_vistos: set[tuple[float, int]] = set()
    for cen in CENARIOS:
        chi_novo = cen.chi not in chis_vistos
        chi_k_novo = (cen.chi, cen.k) not in pares_vistos
        chis_vistos.add(cen.chi)
        pares_vistos.add((cen.chi, cen.k))
        corpo.extend(protegido(
            f"Cenário {cen.rotulo}",
            lambda cen=cen, a=chi_novo, b=chi_k_novo: analisar_cenario(cen, registro, a, b),
            registro))
    corpo.append("## Itens da nota fora das tabelas")
    corpo.append("")
    corpo.extend(protegido("Equilíbrio misto da nota", lambda: conferir_misto_da_nota(registro), registro))
    corpo.append("")
    corpo.extend(protegido("Extremos da fronteira", lambda: conferir_extremos_da_nota(registro), registro))
    corpo.append("")

    falhas = [item for item in registro if not item.ok]
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text("\n".join(cabecalho(registro) + corpo) + "\n", encoding="utf-8")
    print(f"Comparacoes: {len(registro)}. Falhas: {len(falhas)}. Relatorio: {SAIDA.relative_to(RAIZ)}")
    for item in falhas:
        print(f"FALHA: {item.nome}: erro {item.erro:.3e}, tolerancia {item.tol:.1e}")
    return len(falhas)


if __name__ == "__main__":
    sys.exit(1 if rodar() else 0)
