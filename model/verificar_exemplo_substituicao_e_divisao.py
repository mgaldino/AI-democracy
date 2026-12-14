"""Verificacao numerica: substituicao por IA a um custo, grupo unido e grupo em equipes.

IA-dem, passos 1 e 2 do programa de interesses materiais.

Uso, a partir da raiz do projeto:

    python3 -I model/verificar_exemplo_substituicao_e_divisao.py

O script resolve a economia, a barganha e os jogos politicos descritos em
model/exemplo_substituicao_e_divisao.md a partir das primitivas, por metodos
numericos que nao usam as formulas fechadas (bissecao, busca de secao aurea,
varredura em grade, teste de melhor resposta perfil a perfil). Compara cada
grandeza com a formula fechada correspondente e com as tabelas feitas a mao na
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
# Grade para os testes perfil a perfil: fora dos limiares a_n de todos os cenarios,
# onde "preferir parar" depende de uma igualdade exata.
A_GRID_PERFIS: tuple[float, ...] = (0.30, 0.45, 0.55, 0.58, 0.65, 0.80)
# Aliquotas testadas perfil a perfil, como fracao da fronteira superior (a ultima fica acima dela).
FRACOES_TAU: tuple[float, ...] = (0.25, 0.50, 0.90, 1.05)

TAU_STEPS: int = 400         # pontos da grade logaritmica de aliquotas em cada varredura
TAU_PISO: float = 1e-9       # menor aliquota da grade
TOL_ROOT: float = 1e-13      # largura final do intervalo na bissecao
TOL_GOLD_REL: float = 1e-9   # largura final relativa na secao aurea
TOL_EXATA: float = 1e-10     # grandezas obtidas so por bissecao
TOL_COMPARE: float = 1e-6    # grandezas que dependem da secao aurea (precisao ~1e-8 no maximizador)
FOLGA_VIAVEL: float = 1e-11  # folga numerica em oposicao >= ganho do proprietario
FOLGA_LIMIAR: float = 1e-6   # folga na leitura fraca de "preferir parar" sobre um limiar
TOL_PAYOFF: float = 1e-9     # ganho minimo para um desvio contar como lucrativo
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


CENARIOS: tuple[Cenario, ...] = (
    Cenario(2.5, 1.0, 4, "painel da nota", True),
    Cenario(1.8, 1.0, 4, "chi baixo", True),
    Cenario(4.0, 1.0, 4, "chi acima de alpha/(1-alpha)", True),
    Cenario(2.5, 4.0, 3, "so verificacao: c = 4, K = 3", False),
    Cenario(1.8, 0.25, 2, "so verificacao: c = 0,25, K = 2", False),
    Cenario(2.5, 0.01, 4, "so verificacao: tetos de viabilidade ativos", False),
)

# Tabelas feitas a mao em model/exemplo_substituicao_e_divisao.md, secao 5 (chi = 2,5; c = 1; K = 4).
# Colunas: Y, L_A, w_A, Pi, D, r, s, n*, fronteira inferior, fronteira superior.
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
# Colunas: ideal do mediano, aliquota com expectativa de defesa, aliquota com expectativa contraria.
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
# Razao entre as fronteiras com equipes de massa fixa (secao 4.3 da nota), na ordem de A_GRID.
RAZAO_MASSA_NOTA: tuple[str, ...] = ("1,00", "0,75", "0,40", "0,16", "0,13", "0,12", "0,15", "0,35")
# Equilibrio misto da secao 4.4 da nota: a, aliquota, x, probabilidade de implementacao.
MISTO_NOTA: tuple[float, float, str, str] = (0.30, 0.05, "0,571", "0,47")
# Extremos da fronteira superior na secao 5 da nota: (posicao, tolerancia da posicao, valor).
EXTREMOS_NOTA: tuple[tuple[str, float, float, str], ...] = (
    ("primeiro pico", 4.0 / 9.0, 2e-3, "0,080"),
    ("vale", 0.6, 2e-3, "0,048"),
    ("segundo pico", 0.69, 5e-3, "0,1085"),
)


@dataclass
class Comparacao:
    """Uma comparacao entre a solucao numerica e uma referencia (formula fechada ou tabela da nota)."""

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
    """Maximizador de f unimodal em [lo, hi]; para quando o intervalo encolhe a tol_rel da largura inicial."""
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


def maior_aliquota(indicador: Callable[[float], bool]) -> float:
    """Maior aliquota em (0, 1] com indicador verdadeiro.

    Varre uma grade logaritmica, exige que o conjunto verdadeiro seja um intervalo
    inicial da grade (sem isso a nocao de fronteira nao se aplica) e refina a troca
    por bissecao. Devolve 0 se o indicador e falso em toda a grade.
    """
    grade = [TAU_PISO * (1.0 / TAU_PISO) ** (i / (TAU_STEPS - 1)) for i in range(TAU_STEPS)]
    valores = [indicador(tau) for tau in grade]
    if not any(valores):
        return 0.0
    ultimo = max(i for i, valor in enumerate(valores) if valor)
    if not all(valores[: ultimo + 1]):
        raise RuntimeError("o conjunto de aliquotas sustentadas nao e um intervalo inicial")
    if ultimo == TAU_STEPS - 1:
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
    else:
        w = (1.0 + chi) / 2.0
        pi = sigma - 0.5 * (chi - 1.0) * l_a
        d = 0.5 * (chi - 1.0) * l_a
    return {"a": a, "alpha": alpha, "chi": chi, "y": y, "l_a": l_a, "sigma": sigma,
            "w": w, "pi": pi, "d": d, "r": pi / d}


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
    """Ganho de um trabalhador com a aliquota tau em relacao a aliquota zero."""
    return utilidade(tau, renda, y) - utilidade(0.0, renda, y)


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
    """
    valor = interesse(tau, eco["w"], eco["y"])
    if valor <= 0.0:
        return False
    teto = min(1.0, math.sqrt(2.0 * valor / c))
    return oposicao([teto] * k, eco["l_a"] / k, eco) >= tau * eco["pi"] - FOLGA_VIAVEL


def fronteiras_numericas(eco: Economia, c: float, k: int, massa_fixa: float) -> dict[str, float]:
    """Fronteiras por varredura e bissecao, sem formula fechada."""
    l_a = eco["l_a"]
    return {
        "unida": maior_aliquota(lambda tau: defesa_compensa(tau, eco, c, l_a)),
        "sup_equipes": maior_aliquota(lambda tau: defesa_possivel_equipes(tau, eco, c, k)),
        "inf_equipes": maior_aliquota(lambda tau: defesa_compensa(tau, eco, c, l_a / k)),
        "inf_massa": maior_aliquota(lambda tau: defesa_compensa(tau, eco, c, min(massa_fixa, l_a))),
    }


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
        "sup_equipes": unida,
        "inf_equipes": fronteira_fechada(eco, c, max(1.0, s_fechado(eco, k))),
        "inf_massa": fronteira_fechada(eco, c, max(1.0, s_fechado(eco, k_massa))),
    }


def n_estrela_numerico(eco: Economia, k: int) -> Optional[int]:
    """Menor numero de equipes paradas com que o proprietario prefere (fracamente) parar a producao."""
    massa = eco["l_a"] / k
    for n in range(1, k + 1):
        if eco["pi"] - (eco["chi"] - eco["w"]) * n * massa <= FOLGA_LIMIAR:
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
    return "servicos", 1.0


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
        return oposicao([esforco] * ativas, massa_equipe, eco) - ganho

    falta_final = falta(1.0)
    if falta_final < -FOLGA_VIAVEL:
        return None
    if falta_final <= 0.0:
        return 1.0
    return bissecao(falta, 0.0, 1.0)


def ativas_em_equilibrio_numerico(tau: float, eco: Economia, c: float, k: int) -> set[int]:
    """Numeros j para os quais 'j equipes com o mesmo esforco, as demais paradas em zero' e equilibrio de defesa."""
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
def limiares_numericos(alpha: float, chi: float, k: int) -> dict[str, float]:
    """a_chi, a_n para n = 1..K e o maximo da oposicao maxima, por bissecao e secao aurea."""
    def substituir_todos(a: float) -> float:
        eco = economia_numerica(a, alpha, chi)
        return eco["sigma"] - (chi - 1.0) * eco["l_a"]

    def folga_ao_substituir(a: float, n: int) -> float:
        eco = economia_numerica(a, alpha, chi)
        return eco["pi"] - (chi - eco["w"]) * n * eco["l_a"] / k

    limiares = {"a_chi": bissecao(substituir_todos, 1e-6, 1.0 - 1e-6)}
    for n in range(1, k + 1):
        limiares[f"a_{n}"] = bissecao(lambda a, n=n: folga_ao_substituir(a, n), 1e-6, 1.0 - 1e-6)
    a_pico = secao_aurea_max(lambda a: economia_numerica(a, alpha, chi)["d"], 0.01, 0.99)
    limiares["a_pico_d"] = a_pico
    limiares["d_max"] = economia_numerica(a_pico, alpha, chi)["d"]
    return limiares


def limiares_fechados(alpha: float, chi: float, k: int) -> dict[str, float]:
    """Os mesmos limiares pelas formulas das secoes 3.1 e 4.2 da nota."""
    limiares = {"a_chi": (chi - 1.0) / chi}
    for n in range(1, k + 1):
        limiares[f"a_{n}"] = 2.0 * n * (chi - 1.0) / (k + n * (2.0 * chi - 1.0))
    limiares["a_pico_d"] = (chi - 1.0) / chi
    limiares["d_max"] = (chi - 1.0) * alpha / (2.0 * (chi - alpha * (chi - 1.0)))
    return limiares


def folga_de_interesse(a: float, alpha: float, chi: float) -> float:
    """Y - w_A na economia numerica: positivo quando o grupo A quer redistribuicao."""
    eco = economia_numerica(a, alpha, chi)
    return eco["y"] - eco["w"]


# ---------------------------------------------------------------------------
# Registro e formatacao
# ---------------------------------------------------------------------------
def conferir(nome: str, numerico: float, referencia: float, tol: float, tipo: str,
             registro: list[Comparacao]) -> None:
    """Registra |numerico - referencia|, relativo a max(1, |referencia|), contra a tolerancia."""
    erro = abs(numerico - referencia) / max(1.0, abs(referencia))
    registro.append(Comparacao(nome, erro, tol, tipo, erro <= tol))


def conferir_logico(nome: str, condicao: bool, tipo: str, registro: list[Comparacao]) -> None:
    """Registra uma checagem de verdadeiro ou falso (erro 0 ou 1, tolerancia 0,5)."""
    registro.append(Comparacao(nome, 0.0 if condicao else 1.0, 0.5, tipo, condicao))


def ler_nota(texto: str) -> tuple[float, float]:
    """Valor e tolerancia de arredondamento de um numero escrito a mao com virgula decimal."""
    casas = len(texto.split(",")[1]) if "," in texto else 0
    return float(texto.replace(",", ".")), 0.51 * 10.0 ** (-casas)


def fmt(x: Optional[float], casas: int = 4) -> str:
    """Numero com virgula decimal; 'nenhum' para None."""
    if x is None:
        return "nenhum"
    return f"{x:.{casas}f}".replace(".", ",")


def tabela(cabecalho: Sequence[str], linhas: Sequence[Sequence[str]]) -> list[str]:
    """Tabela em Markdown."""
    saida = ["| " + " | ".join(cabecalho) + " |", "|" + "---|" * len(cabecalho)]
    saida.extend("| " + " | ".join(linha) + " |" for linha in linhas)
    return saida


# ---------------------------------------------------------------------------
# Analise por cenario
# ---------------------------------------------------------------------------
def analisar_cenario(cen: Cenario, registro: list[Comparacao]) -> list[str]:
    """Roda todas as comparacoes de um cenario e devolve o bloco de texto correspondente."""
    marca = f"chi={cen.chi}, c={cen.c}, K={cen.k}"
    texto: list[str] = [f"## Cenario: {cen.rotulo} ($\\chi = {fmt(cen.chi, 2)}$, $c = {fmt(cen.c, 2)}$, $K = {cen.k}$)", ""]

    # Limiares
    lim_num = limiares_numericos(ALPHA, cen.chi, cen.k)
    lim_fec = limiares_fechados(ALPHA, cen.chi, cen.k)
    for chave, valor in lim_fec.items():
        conferir(f"{marca}: limiar {chave}", lim_num[chave], valor, TOL_COMPARE, "limiar", registro)
    texto.append("Limiares (numerico): " + "; ".join(
        f"{chave} = {fmt(lim_num[chave])}" for chave in lim_fec) + ".")

    # Interesse do grupo A na redistribuicao
    grade_fina = [i / 1000.0 for i in range(1, 1000)]
    menor_folga = min(folga_de_interesse(a, ALPHA, cen.chi) for a in grade_fina)
    corte = ALPHA / (1.0 - ALPHA)
    if cen.chi < corte:
        conferir_logico(f"{marca}: Y > w_A em toda a grade de a (chi < alpha/(1-alpha))",
                        menor_folga > 0.0, "interesse", registro)
        texto.append(f"Menor valor de $Y - w_A$ na grade de $a$: {fmt(menor_folga, 5)} (positivo: o grupo mantem o interesse).")
    else:
        a_0 = bissecao(lambda a: -folga_de_interesse(a, ALPHA, cen.chi), 0.01, lim_fec["a_chi"])
        a_volta = bissecao(lambda a: folga_de_interesse(a, ALPHA, cen.chi), lim_fec["a_chi"], 0.999)
        conferir(f"{marca}: a_0 (perde o interesse)", a_0, (2.0 * ALPHA - 1.0) / ALPHA,
                 TOL_COMPARE, "interesse", registro)
        conferir(f"{marca}: a' (interesse volta)", a_volta, (cen.chi - 1.0) / (ALPHA * (cen.chi + 1.0)),
                 TOL_COMPARE, "interesse", registro)
        conferir_logico(f"{marca}: Y < w_A em algum ponto (chi >= alpha/(1-alpha))",
                        menor_folga < 0.0, "interesse", registro)
        texto.append(f"O grupo perde o interesse em $a_0 = {fmt(a_0)}$ e o recupera em $a' = {fmt(a_volta)}$.")
    texto.append("")

    # Painel em A_GRID
    linhas_painel: list[list[str]] = []
    linhas_taxa: list[list[str]] = []
    razoes_massa: list[float] = []
    for a in A_GRID:
        num = economia_numerica(a, ALPHA, cen.chi)
        fec = economia_fechada(a, ALPHA, cen.chi)
        for chave in ("y", "l_a", "sigma"):
            conferir(f"{marca}, a={a}: {chave}", num[chave], fec[chave], TOL_EXATA, "economia", registro)
        for chave in ("w", "pi", "d", "r"):
            conferir(f"{marca}, a={a}: {chave}", num[chave], fec[chave], TOL_COMPARE, "barganha", registro)

        f_num = fronteiras_numericas(num, cen.c, cen.k, MASSA_FIXA)
        f_fec = fronteiras_fechadas(fec, cen.c, cen.k, MASSA_FIXA)
        for chave, valor in f_fec.items():
            conferir(f"{marca}, a={a}: fronteira {chave}", f_num[chave], valor, TOL_COMPARE, "fronteira", registro)

        n_num = n_estrela_numerico(num, cen.k)
        conferir_logico(f"{marca}, a={a}: n*", n_num == n_estrela_fechado(fec, cen.k), "n*", registro)
        s_num = num["pi"] / ((cen.chi - num["w"]) * num["l_a"] / cen.k)
        conferir(f"{marca}, a={a}: s", s_num, s_fechado(fec, cen.k), TOL_COMPARE, "barganha", registro)

        grupo, renda = renda_do_mediano(num)
        ideal_num = aliquota_ideal_numerica(renda, num["y"])
        renda_fec = fec["w"] if fec["l_a"] > 0.5 else 1.0
        ideal_fec = max(0.0, 1.0 - renda_fec / fec["y"])
        conferir(f"{marca}, a={a}: ideal do mediano", ideal_num, ideal_fec, TOL_COMPARE, "aliquota", registro)
        taxa_defesa = min(ideal_num, f_num["unida"])
        taxa_contraria = min(ideal_num, f_num["inf_equipes"])
        razao_massa = f_num["inf_massa"] / f_num["unida"] if f_num["unida"] > TAU_MINIMO else math.nan
        razoes_massa.append(razao_massa)

        if cen.rotulo == "painel da nota":
            valores = {"y": num["y"], "l_a": num["l_a"], "w": num["w"], "pi": num["pi"], "d": num["d"],
                       "r": num["r"], "s": s_num, "tau_inf": f_num["inf_equipes"], "tau_sup": f_num["unida"]}
            for coluna, escrito in zip(COLUNAS_NOTA, TABELA_NOTA[a]):
                if coluna == "n_estrela":
                    esperado = None if escrito == "nenhum" else int(escrito)
                    conferir_logico(f"nota, a={a}: n*", n_num == esperado, "nota", registro)
                    continue
                referencia, tol = ler_nota(escrito)
                registro.append(Comparacao(f"nota, a={a}: {coluna}", abs(valores[coluna] - referencia),
                                           tol, "nota", abs(valores[coluna] - referencia) <= tol))
            for nome, valor, escrito in zip(("ideal do mediano", "aliquota com defesa", "aliquota contraria"),
                                            (ideal_num, taxa_defesa, taxa_contraria), TAXA_NOTA[a]):
                referencia, tol = ler_nota(escrito)
                registro.append(Comparacao(f"nota, a={a}: {nome}", abs(valor - referencia),
                                           tol, "nota", abs(valor - referencia) <= tol))
            referencia, tol = ler_nota(RAZAO_MASSA_NOTA[A_GRID.index(a)])
            registro.append(Comparacao(f"nota, a={a}: razao com massa fixa", abs(razao_massa - referencia),
                                       tol, "nota", abs(razao_massa - referencia) <= tol))

        linhas_painel.append([fmt(a, 2), fmt(num["y"]), fmt(num["l_a"]), fmt(num["w"]), fmt(num["pi"]),
                              fmt(num["d"]), fmt(num["r"], 3), fmt(s_num, 3),
                              "nenhum" if n_num is None else str(n_num),
                              fmt(f_num["inf_equipes"]), fmt(f_num["unida"]), fmt(f_num["sup_equipes"]),
                              fmt(razao_massa, 2)])
        linhas_taxa.append([fmt(a, 2), grupo, fmt(ideal_num), fmt(taxa_defesa), fmt(taxa_contraria)])

    if cen.no_painel:
        texto.extend(tabela(("$a$", "$Y$", "$L_A$", "$w_A$", "$\\Pi$", "$D$", "$r$", "$s$", "$n^*$",
                             "$\\underline\\tau$", "$\\bar\\tau$ (unido)", "$\\bar\\tau$ (equipes)",
                             "razao, massa fixa"), linhas_painel))
        texto.append("")
        texto.extend(tabela(("$a$", "Mediano", "Ideal do mediano", "Com expectativa de defesa",
                             "Com expectativa contraria"), linhas_taxa))
        texto.append("")

    # Testes perfil a perfil e equilibrio misto
    pontos = 0
    divergencias: list[str] = []
    linhas_misto: list[list[str]] = []
    for a in A_GRID_PERFIS:
        num = economia_numerica(a, ALPHA, cen.chi)
        fec = economia_fechada(a, ALPHA, cen.chi)
        fronteira = fronteira_fechada(fec, cen.c, fec["r"])
        if fronteira <= TAU_MINIMO:
            continue
        for fracao in FRACOES_TAU:
            tau = fracao * fronteira
            achado = ativas_em_equilibrio_numerico(tau, num, cen.c, cen.k)
            previsto = ativas_em_equilibrio_fechado(tau, fec, cen.c, cen.k)
            pontos += 1
            if achado != previsto:
                divergencias.append(f"a={a}, tau={tau:.6f}: numerico {sorted(achado)}, formula {sorted(previsto)}")
            conferir_logico(f"{marca}, a={a}, tau={fracao} tau_sup: perfis de defesa em equilibrio",
                            achado == previsto, "perfil", registro)
            if fracao > 1.0:
                conferir_logico(f"{marca}, a={a}: nenhum perfil de defesa acima da fronteira superior",
                                not achado, "perfil", registro)
            else:
                conferir_logico(f"{marca}, a={a}, tau={fracao} tau_sup: existe perfil de defesa",
                                bool(achado), "perfil", registro)
        inferior = fronteira_fechada(fec, cen.c, max(1.0, s_fechado(fec, cen.k)))
        tau_misto = 0.5 * inferior
        misto = misto_numerico(tau_misto, num, cen.c, cen.k)
        conferir_logico(f"{marca}, a={a}: equilibrio misto existe abaixo da fronteira inferior",
                        misto is not None, "misto", registro)
        if misto is not None:
            x_num, prob_num, desvio = misto
            x_fec, prob_fec = misto_fechado(tau_misto, fec, cen.c, cen.k)
            conferir(f"{marca}, a={a}: misto, x", x_num, x_fec, TOL_COMPARE, "misto", registro)
            conferir(f"{marca}, a={a}: misto, probabilidade", prob_num, prob_fec, TOL_COMPARE, "misto", registro)
            conferir_logico(f"{marca}, a={a}: misto sem desvio puro lucrativo", desvio <= TOL_PAYOFF,
                            "misto", registro)
            linhas_misto.append([fmt(a, 2), fmt(tau_misto, 5), fmt(x_num, 4), fmt(prob_num, 4)])
    texto.append(f"Perfis de defesa testados por melhor resposta em {pontos} pares ($a$, $\\tau$); "
                 f"divergencias em relacao a secao 4.3 da nota: {len(divergencias)}.")
    texto.extend(f"- {item}" for item in divergencias)
    texto.append("")
    if cen.no_painel and linhas_misto:
        texto.append("Equilibrio misto simetrico em $\\tau = \\underline\\tau/2$:")
        texto.append("")
        texto.extend(tabela(("$a$", "$\\tau$", "$x$", "Prob. de implementacao"), linhas_misto))
        texto.append("")
    return texto


def conferir_misto_da_nota(registro: list[Comparacao]) -> list[str]:
    """Confere o exemplo de equilibrio misto da secao 4.4 da nota."""
    a, tau, x_escrito, prob_escrita = MISTO_NOTA
    cen = CENARIOS[0]
    misto = misto_numerico(tau, economia_numerica(a, ALPHA, cen.chi), cen.c, cen.k)
    if misto is None:
        conferir_logico("nota: equilibrio misto da secao 4.4 existe", False, "nota", registro)
        return ["Equilibrio misto da secao 4.4 da nota: nao encontrado."]
    for nome, valor, escrito in (("x", misto[0], x_escrito), ("probabilidade", misto[1], prob_escrita)):
        referencia, tol = ler_nota(escrito)
        registro.append(Comparacao(f"nota: misto em a={a}, tau={tau}, {nome}", abs(valor - referencia),
                                   tol, "nota", abs(valor - referencia) <= tol))
    return [f"Equilibrio misto da secao 4.4 da nota ($a = {fmt(a, 2)}$, $\\tau = {fmt(tau, 2)}$): "
            f"$x = {fmt(misto[0])}$, probabilidade de implementacao {fmt(misto[1])}."]


def conferir_extremos_da_nota(registro: list[Comparacao]) -> list[str]:
    """Localiza os picos e o vale da fronteira superior no painel da nota e compara com a secao 5."""
    cen = CENARIOS[0]

    def fronteira(a: float) -> float:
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
    conferir_logico("nota: a fronteira superior tem um minimo local interior na grade", len(minimos) == 1,
                    "nota", registro)
    texto = [f"Extremos locais da fronteira superior na grade de passo 0,02: {len(maximos)} maximos, "
             f"{len(minimos)} minimo interior."]
    if len(maximos) != 2 or len(minimos) != 1:
        return texto
    achados = (
        secao_aurea_max(fronteira, grade[maximos[0] - 1], grade[maximos[0] + 1]),
        secao_aurea_max(lambda a: -fronteira(a), grade[minimos[0] - 1], grade[minimos[0] + 1]),
        secao_aurea_max(fronteira, grade[maximos[1] - 1], grade[maximos[1] + 1]),
    )
    for (nome, posicao, tol_posicao, escrito), achado in zip(EXTREMOS_NOTA, achados):
        valor = fronteira(achado)
        referencia, tol = ler_nota(escrito)
        registro.append(Comparacao(f"nota: {nome}, posicao", abs(achado - posicao), tol_posicao, "nota",
                                   abs(achado - posicao) <= tol_posicao))
        registro.append(Comparacao(f"nota: {nome}, valor", abs(valor - referencia), tol, "nota",
                                   abs(valor - referencia) <= tol))
        texto.append(f"- {nome}: $a = {fmt(achado)}$, $\\bar\\tau = {fmt(valor)}$.")
    return texto


# ---------------------------------------------------------------------------
# Execucao
# ---------------------------------------------------------------------------
def rodar() -> int:
    """Roda todos os cenarios, grava o relatorio e devolve o numero de comparacoes que falharam."""
    registro: list[Comparacao] = []
    corpo: list[str] = []
    for cen in CENARIOS:
        corpo.extend(analisar_cenario(cen, registro))
    corpo.append("## Itens da nota fora das tabelas")
    corpo.append("")
    corpo.extend(conferir_misto_da_nota(registro))
    corpo.append("")
    corpo.extend(conferir_extremos_da_nota(registro))
    corpo.append("")

    falhas = [item for item in registro if not item.ok]
    tipos = sorted({item.tipo for item in registro})
    linhas_resumo = []
    for tipo in tipos:
        do_tipo = [item for item in registro if item.tipo == tipo]
        linhas_resumo.append([tipo, str(len(do_tipo)), str(sum(not item.ok for item in do_tipo)),
                              f"{max(item.erro for item in do_tipo):.2e}",
                              f"{max(item.tol for item in do_tipo):.2e}"])

    cabeca = [
        "# Verificacao numerica: substituicao por IA e divisao em equipes (passos 1 e 2)",
        "",
        "**Data**: 2026-12-14",
        "**Script**: `model/verificar_exemplo_substituicao_e_divisao.py` (comando: `python3 -I model/verificar_exemplo_substituicao_e_divisao.py`)",
        "**Nota conferida**: `model/exemplo_substituicao_e_divisao.md`",
        "",
        "Cada grandeza e obtida das primitivas por metodo numerico (bissecao, secao aurea, varredura de "
        "aliquotas, teste de melhor resposta) e comparada com a formula fechada da nota. No painel da nota, "
        "os numeros tambem sao comparados com as tabelas feitas a mao, com tolerancia igual ao arredondamento "
        "de cada casa escrita. Os testes perfil a perfil usam uma grade de $a$ fora dos limiares $a_n$.",
        "",
        "## Resumo",
        "",
        f"Comparacoes: {len(registro)}. Falhas: {len(falhas)}.",
        "",
    ]
    cabeca.extend(tabela(("Tipo", "Comparacoes", "Falhas", "Maior erro", "Maior tolerancia"), linhas_resumo))
    cabeca.append("")
    if falhas:
        cabeca.append("### Falhas")
        cabeca.append("")
        cabeca.extend(f"- {item.nome}: erro {item.erro:.3e}, tolerancia {item.tol:.1e} ({item.tipo})"
                      for item in falhas)
        cabeca.append("")

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text("\n".join(cabeca + corpo) + "\n", encoding="utf-8")
    print(f"Comparacoes: {len(registro)}. Falhas: {len(falhas)}. Relatorio: {SAIDA.relative_to(RAIZ)}")
    for item in falhas:
        print(f"FALHA: {item.nome}: erro {item.erro:.3e}, tolerancia {item.tol:.1e}")
    return len(falhas)


if __name__ == "__main__":
    sys.exit(1 if rodar() else 0)
