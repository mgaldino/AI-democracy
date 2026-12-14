# Revisão de código: `model/verificar_exemplo_capacidade_disruptiva.py`

**Data**: 2026-12-11
**Método**: leitura estática com a skill `review-python`, anterior à primeira execução. Revisor distinto do autor do script. O script não foi executado nem editado.
**Fonte de verdade do domínio**: `model/exemplo_capacidade_disruptiva.md`, seções 2 a 7.
**Rubrica**: `~/.claude/rules/quality-gates.md`, seção "Python Scripts (.py)".
**Versão revisada**: SHA-256 `712c7830e3eec819dedf62872634a6d5156237887e53d3bbb343edefc7c0aa5d` (365 linhas).
**Ambiente conferido**: `python3 --version` devolve 3.15.0; o script exige 3.9 ou superior (`dict[str, float]` avaliado em tempo de execução na linha 39).

## Resumo executivo

O script traduz corretamente a nota: a economia é resolvida pelas condições de equilíbrio (bisseção), a barganha pelo produto de Nash com os pagamentos de desacordo da seção 3 (seção áurea), e as duas condições de dissuasão da seção 5 estão codificadas sem erro, tanto para três grupos quanto para a federação única. Não encontrei bug de domínio nem de método numérico. As fragilidades estão no poder de teste: com `c = 1` nenhuma comparação detecta um erro na posição de `c`; o limite físico do caso de três grupos nunca fica ativo; no painel `theta = 0` a restrição de dissuasão nunca fica ativa antes de `a_m`; e o bloco de pagamentos laterais testa um ponto por linha de uma afirmação que a nota faz para toda alíquota positiva.

## Nota geral: B (82/100)

**PODE RODAR**

Alcance do veredito: a execução é segura e, pelo que a leitura permite concluir, produz números corretos para o que o script calcula. O arquivo de resultados gerado pela versão atual não serve como verificação (i) da seção 7 da nota, (ii) da posição de `c` nas fórmulas da seção 5, nem (iii) dos Resultados 2 e 3 da seção 6. Esses três pontos dependem das correções M1, M2 e m1.

Escolha que fica com quem coordena, com os dois lados:

- **Rodar agora e corrigir depois**: custa alguns segundos e confirma já as formas fechadas das seções 2, 3 e 5 nos pontos em que elas são exercitadas. O arquivo de resultados terá de ser regenerado depois das correções, e a linha "268 comparações" dele superestima o que foi conferido (ver m3).
- **Corrigir M1, M2 e m1 antes de rodar**: segue a prática do projeto de iterar até nota A antes da primeira execução e gera um único arquivo de resultados. Exige nova rodada de revisão do script alterado.

Recomendo a segunda, porque as correções mudam o conteúdo do arquivo de resultados que a nota cita.

### Pontuação pela rubrica

Itens listados na rubrica de scripts Python:

| Item da rubrica | Situação | Dedução |
|---|---|---|
| Erro de sintaxe / import falha (-100) | Nenhum encontrado na leitura (sem conferência por compilador, ver "O que não pude verificar") | 0 |
| Bug no domínio (-30) | Nenhum encontrado | 0 |
| Caminhos absolutos hardcoded (-20) | Não há; `RAIZ` deriva de `__file__` (linha 36) | 0 |
| Erros-padrão inadequados (-20) | Não se aplica | 0 |
| Seed faltando (-10) | Não se aplica; não há aleatoriedade | 0 |
| Sem type hints (-5) | Todas as funções têm anotações | 0 |
| Resultados não formatados (-5) | Tabela Markdown formatada | 0 |
| Imports desorganizados (-2) | Só biblioteca padrão, em ordem | 0 |
| `.apply()` (-2) | Não se aplica | 0 |
| Sem docstrings (-1) | Todas as funções têm docstring, inclusive as internas | 0 |

A rubrica não tem linha para poder de teste de um script de verificação. As deduções abaixo são problemas fora da lista, precificados nos patamares da própria rubrica (Major -5; Minor -1 ou -2):

| # | Severidade | Problema | Dedução |
|---|---|---|---|
| M1 | Major | Bloco de pagamentos laterais testa um ponto por linha e é pulado em 9 de 24 linhas | -5 |
| M2 | Major | Cobertura de parâmetros: `c = 1` único; limite físico de três grupos nunca ativo; dissuasão frouxa em `theta = 0` | -5 |
| m1 | Minor | Resultados 2 e 3 sem asserção; a tabela não separa o teto de dissuasão da alíquota de equilíbrio | -2 |
| m2 | Minor | Formas fechadas de `s` e de `M_A` não são comparadas | -1 |
| m3 | Minor | Linha de conferência conta como "numérico contra fórmula fechada" checagens que não são desse tipo | -1 |
| m4 | Minor | `conferir` deixa passar `NaN` | -1 |
| m5 | Minor | Docstring da bisseção afirma monotonicidade que um dos usos não tem; parâmetros sem validação | -1 |
| m6 | Minor | Tolerância absoluta na seção áurea; esgotamento de `max_iter` silencioso | -1 |
| m7 | Minor | Falha na primeira divergência e não grava nada em disco | -1 |
| | | **Total** | **-18** |

**Nota: 100 - 18 = 82/100, letra B.** Pela leitura estrita da rubrica (só itens listados) a nota seria 100; os 18 pontos refletem o que o script deixa de verificar.

## Problemas críticos

Nenhum.

## Problemas Major

### M1. Bloco de pagamentos laterais (linhas 324-338)

**O que está errado.** O bloco faz o que os comentários dele dizem (avalia na alíquota sustentada com três grupos), mas isso é menos do que a seção 7 da nota afirma.

1. A seção 7 afirma que o proprietário ganha comprando $A$ "para todo $a \in (0,1)$" e conclui que "nenhuma alíquota positiva se sustenta". É uma afirmação para toda alíquota positiva. O bloco testa uma única alíquota por linha, `tau = tres` (linha 327).
2. Onde `tres` é zero o teste é pulado pela guarda `tau > TAU_MINIMO` (linha 336). Pelas contas à mão (tabela na seção "Valores esperados"), isso ocorre em 9 das 24 linhas: `a = 0` nos dois painéis, `a >= 0.7` em `theta = 0`, e `a in {0.9, 0.95}` em `theta = 0.5`.
3. A condição $V_S > 0$, que a nota usa no mesmo passo, não é testada.
4. A "identidade do peso morto" (linhas 333-335) é contábil. Substituindo as definições, o resíduo é `tau * (lucro + L_A * w_A + s - Y)`, e como `lucro + L_A * w_A + s = 1 + excedente`, o resíduo é `-tau * excesso_servicos(Y)`: o resíduo da bisseção da linha 106 multiplicado por `tau`. A checagem repete, com tolerância `1e-9`, o que a bisseção garante a `1e-13`, e é vazia (`0 = 0`) nas 9 linhas em que `tau` é zero.

**Correção sugerida.** Trocar o teste pontual por uma varredura em `tau`, e a identidade disfarçada pela identidade da renda, explícita e válida em todas as linhas.

```python
PASSOS_LATERAIS: int = 2000  # junto aos demais parametros


def conferir_pagamentos_laterais(eco: Economia, passos: int = PASSOS_LATERAIS) -> None:
    """Secao 7: para toda aliquota em (0, ideal de S], V_S > 0 e o proprietario ganha comprando A.

    O preco usado e o interesse bruto de A, L_A * V_A, que e um teto para o que A exigiria.
    """
    tau_max = 1.0 - 1.0 / eco["Y"]  # ideal do trabalhador de servicos
    for k in range(1, passos + 1):
        tau = tau_max * k / passos
        v_s = interesse(tau, 1.0, eco["Y"])
        preco_a = eco["L_A"] * max(interesse(tau, eco["w_A"], eco["Y"]), 0.0)
        sobra = tau * eco["lucro"] - preco_a
        if not (v_s > 0.0 and sobra > 0.0):
            raise AssertionError(
                f"pagamentos laterais: a={eco['a']}, tau={tau}, V_S={v_s}, sobra={sobra}")
```

Em `rodar`, dentro do laço em `a`:

```python
            if a > 0.0:
                conferir_pagamentos_laterais(num)
            conferir(f"identidade da renda (a={a}, theta={theta})",
                     num["L_A"] * num["w_A"] + num["s"] + num["lucro"], num["Y"],
                     1e-10, registro)
```

A asserção não gera falso alarme: para `a > 0`, `sobra = tau * [s * (Y - 1) + L_A * tau * Y / 2]` quando $V_A > 0$ e `tau * lucro` quando $V_A \le 0$, e $V_S \ge \tau (Y-1)/2$ para $\tau \le 1 - 1/Y$. Na grade, o menor valor de `s * (Y - 1)` é cerca de 0,02, ordens de grandeza acima do ruído numérico. A coluna "Sobra do proprietário ao comprar A" pode continuar na tabela, avaliada em `tres`, como informação.

### M2. Cobertura de parâmetros insuficiente para o que as comparações pretendem atestar (linhas 26-27, 178-182, 187, 223-224)

**O que está errado.**

1. `C_COORD = 1.0` é o único valor de `c`. Com `c = 1`, `capacidade = L_A * d_A ** 2 / c` (linhas 178 e 187) e os termos `c * rho` e `L_A * c * rho` (linhas 223-224) não distinguem `c` de `1/c`, de `c ** 2` ou da ausência de `c`. Conferi à mão que a posição está certa ($G^2/(2M_A) = \tau^2 \rho c L_A / 2$), mas o script não tem como atestar isso.
2. O limite físico `limite_fisico = L_A * d_A` de `oposicao_maxima_tres_grupos` (linhas 181-182) nunca fica ativo. Na grade, o maior teto de dissuasão com três grupos é cerca de 0,094 em `theta = 0.5` (`a = 0.7`), abaixo de $\beta/(1-\beta) = 1/3$, e cerca de 0,078 em `theta = 0` (`a = 0.4`), abaixo do limite 1. O limite físico só é exercitado na federação única, em 4 linhas (`theta = 0.5`, `a >= 0.8`).
3. Em `theta = 0` com `c = 1`, a restrição de dissuasão de três grupos nunca fica ativa antes de `a_m`. Com $A$ mediano, o ideal é $(Y - w_A)/Y$ e o teto é $2(Y - w_A)/(Y + c\rho)$; o ideal fica abaixo do teto sempre que $c\rho \le Y$, e aqui $c\rho = 1 \le Y$. Depois de `a_m` a alíquota é zero. Logo, no painel `theta = 0`, a fórmula $2(Y - w_A)/(Y + c\rho)$ não é conferida em nenhuma linha: as comparações "sustentada três grupos" desse painel repetem a comparação do ideal (6 linhas) ou comparam zero com zero (5 linhas). Com `theta = 0`, além disso, $\rho = 1$ e um erro que trocasse $\rho$ por $1/\rho$ passaria.

Composição das 48 comparações de alíquota sustentada, pelas contas à mão:

| Termo ativo no mínimo | Três grupos, θ=0 | Três grupos, θ=0,5 | Federação, θ=0 | Federação, θ=0,5 | Total |
|---|---|---|---|---|---|
| Degenerado (`a = 0`) | 1 | 1 | 1 | 1 | 4 |
| Ideal do mediano (repete a checagem do ideal) | 6 | 0 | 6 | 0 | 12 |
| Zero porque $w_A \ge Y$ | 5 | 2 | 0 | 0 | 7 |
| Fórmula de dissuasão | 0 | 9 | 5 | 7 | 21 |
| Limite físico $\beta/(1-\beta)$ | 0 | 0 | 0 | 4 | 4 |

**Correção sugerida.** Extrair o corpo do laço em `theta` de `rodar` para uma função que recebe `(theta, c)` e devolve as linhas da tabela, e chamá-la também para cenários só de verificação, sem imprimir a tabela deles:

```python
# (theta, c) usados apenas na conferencia; a tabela continua em THETAS x C_COORD
CENARIOS_EXTRAS: tuple[tuple[float, float], ...] = (
    (0.0, 4.0),    # c != 1; dissuasao de tres grupos ativa para todo a em (0, a_m)
    (0.5, 0.25),   # c != 1 com rho != 1
    (0.8, 0.01),   # limite fisico ativo no caso de tres grupos para a >= 0.2
)
```

Conferência à mão de que os cenários fazem o que o comentário diz: em `(0, 4)`, $c\rho = 4 > Y$ para todo $a < 1$ (pois $Y < 4$); em `(0.8, 0.01)`, $\beta = 0{,}1$, o limite físico é 0,111, e em `a = 0.3` o teto de dissuasão é 0,236 e o ideal de $A$ é 0,192, ambos acima do limite. Em `(0.8, 0.01)`, $a_0 = 0{,}963$ e a bisseção de `a_0` em `[1e-6, 0.999]` continua enquadrada.

## Problemas Minor

### m1. Resultados 2 e 3 sem asserção; tabela sem o teto de dissuasão (linhas 197-213, 294-298, 313-322) — -2

**O que está errado.** As colunas "Sustentada" são $\tau^* = \min\{\text{ideal do mediano}, \bar\tau\}$, como manda a seção 5. Os Resultados 2 e 3 da nota falam do formato de $\bar\tau(a)$ e $\bar\tau_U(a)$, que a tabela não mostra, e nenhuma asserção testa formato algum. A tabela tampouco diz qual termo do mínimo está ativo, de modo que o leitor não sabe se uma linha exercita o jogo de dissuasão. Consequência concreta para `theta = 0` (ver "Observações sobre a nota", N1): as duas colunas "Sustentada" coincidem para todo `a <= 0.6` e a da federação não é monótona.

**Correção sugerida.**

1. Calcular também os tetos, varrendo `[0, 1]` em vez de `[0, ideal]`, e compará-los com `min(formula, teto_fisico)`:

```python
            if a > 0.0:
                teto_tres = aliquota_sustentada_numerica(num, C_COORD, 1.0,
                                                         oposicao_maxima_tres_grupos)
                teto_unica = aliquota_sustentada_numerica(num, C_COORD, 1.0,
                                                          oposicao_maxima_federacao_unica)
```

   Atenção: essa comparação tem de pular `a = 0`. Em `a = 0` o lucro é zero, `G = 0`, toda alíquota passa no teste da linha 211 e a varredura em `[0, 1]` devolveria 1, enquanto a fórmula dá 0. A tolerância adequada é `2.0 / TAU_STEPS + 1e-6`. `aliquotas_fechadas` precisa devolver também os dois tetos sem o corte pelo ideal.
2. Acrescentar à tabela as colunas dos dois tetos e uma coluna "restrição ativa" com os rótulos `ideal`, `dissuasão`, `limite físico`, `sem interesse`.
3. Acrescentar asserções de formato sobre as linhas com `a > 0`: `M_A` crescente em `a`; teto da federação não decrescente em `a`, com folga de um passo de grade (no patamar do limite físico dois valores vizinhos podem diferir por um passo); teto de três grupos positivo para `a < a_0` e zero para `a >= a_0`; ideal do mediano de serviços crescente.

### m2. Formas fechadas de `s` e de `M_A` não são comparadas (linhas 140 e 340) — -1

**O que está errado.** Em `economia_fechada`, `"s": 1.0 - emprego_a` não usa a fórmula da nota, $s = (1-\alpha)/(1-a\alpha)$; a comparação de `s` repete a de `L_A` dos dois lados. A fórmula $M_A = \beta^2 a^2 \alpha / (c\,(1-a)(1-a\alpha))$ da seção 3 não é comparada com nada, embora `M_A` vá para a tabela (linha 340). A docstring do módulo (linhas 9-10) diz que o script "compara cada grandeza com a fórmula fechada correspondente".

**Correção sugerida.** Linha 140:

```python
        "a": a, "Y": y, "L_A": emprego_a, "s": (1.0 - alpha) / (1.0 - a * alpha),
        "excedente": excedente,
```

Depois da linha 340:

```python
            m_a_fechada = beta ** 2 * a ** 2 * ALPHA / (C_COORD * (1.0 - a) * (1.0 - a * ALPHA))
            conferir(f"M_A (a={a}, theta={theta})", capacidade, m_a_fechada,
                     TOL_COMPARE * max(1.0, m_a_fechada), registro)
```

A tolerância relativa é necessária porque `M_A` chega a cerca de 11,8 em `a = 0.95`, `theta = 0`; o erro esperado ali é da ordem de `3e-7`.

### m3. Linha de conferência superestima (linhas 348-354) — -1

**O que está errado.** O relatório dirá "268 comparações entre solução numérica e fórmula fechada" (2 × [2 + 12 × 11]). Desse total, 24 são a identidade contábil de M1, 24 são a comparação redundante de `s` (m2), e das 48 de alíquota sustentada só 25 exercitam a fórmula de dissuasão ou o limite físico (tabela em M2).

**Correção sugerida.** Dar a `conferir` um argumento `tipo` (`"forma fechada"`, `"identidade"`), guardar o termo ativo de cada comparação de alíquota, e reportar as contagens por tipo e por termo ativo no lugar do total único.

### m4. `conferir` deixa passar `NaN` (linha 264) — -1

**O que está errado.** `abs(nan - x) > tol` é falso, então um `NaN` passa como aprovado e depois corrompe o `max` da linha 348. Com a biblioteca padrão o risco é baixo (`math.sqrt` de negativo e divisão por zero levantam exceção), mas a função é a última barreira.

**Correção sugerida.** Linha 264: `if not erro <= tol:`.

### m5. Docstring da bisseção e validação de parâmetros (linhas 48, 238, 246) — -1

**O que está errado.** A docstring diz "Raiz de f crescente". `salario_menos_media` não é crescente em `[1e-6, 0.999]`: $w_A - Y = a\,[\beta/(1-a) - \alpha/(1-a\alpha)]$ parte de zero, cai (derivada $\beta - \alpha < 0$ em $a = 0$), e só depois sobe. O resultado continua correto porque o numerador é linear em $a$ e há uma única troca de sinal no intervalo, que a bisseção encontra; o que está errado é a premissa escrita. Além disso, o script não valida os parâmetros: com `ALPHA <= 0.5` a bisseção de `a_m` falha, e com $\beta \ge \alpha$ a de `a_0` falha, ambas com a mensagem genérica "bissecao sem troca de sinal".

**Correção sugerida.** Docstring: `"""Raiz de f continua com uma unica troca de sinal em [lo, hi]; exige f(lo) <= 0 <= f(hi)."""`. No início de `rodar`:

```python
    if not 0.5 < ALPHA < 1.0:
        raise ValueError("o exemplo supoe 1/2 < alpha < 1, para que a_m esteja em (0, 1)")
    for theta in THETAS:
        if not 0.0 <= theta < 1.0 or (1.0 - theta) / 2.0 >= ALPHA:
            raise ValueError(f"theta={theta}: o exemplo supoe 0 <= theta < 1 e beta < alpha")
```

### m6. Tolerância absoluta na seção áurea e esgotamento silencioso de iterações (linhas 52-60, 66-67, 72-83) — -1

**O que está errado.** `TOL_GOLD = 1e-9` é absoluta. Quando o intervalo é pequeno a precisão relativa some: no teste isolado (seção "Teste isolado das rotinas"), com largura `7.5e-7` o erro relativo do maximizador foi `2.3e-4`. Isso ocorre na chamada de `economia_numerica(1e-6, ...)` feita pela bisseção de `a_0` (linha 246). Não afeta o resultado atual: o sinal de `salario_menos_media(1e-6)` é cerca de `-2.5e-7`, com erro da ordem de `1e-9`. As duas rotinas devolvem o ponto médio sem aviso quando `max_iter` se esgota.

**Correção sugerida.** Em `secao_aurea_max`, fixar o critério no início, `limite = tol * (hi - lo)`, substituir a linha 66 por `if hi <= lo:` e a linha 81 por `if hi - lo < limite:`. Nas duas rotinas, usar `for ... else` para levantar `RuntimeError` quando o laço termina sem `break`:

```python
    for _ in range(max_iter):
        ...
        if hi - lo < tol:
            break
    else:
        raise RuntimeError("bissecao nao convergiu em max_iter iteracoes")
```

### m7. Falha na primeira divergência, sem registro em disco (linhas 264-265, 337-338, 359) — -1

**O que está errado.** `conferir` levanta `AssertionError` na primeira divergência e `SAIDA.write_text` só é alcançado se tudo passar. Uma execução que falha não deixa nada em disco e mostra só a primeira divergência, o que contraria a regra do projeto de resultados sempre em disco e alonga a depuração.

**Correção sugerida.** `conferir` passa a acumular as falhas numa lista; `rodar` grava o relatório com uma seção "Falhas" e termina com `raise SystemExit(1)` se a lista não estiver vazia. Acrescentar `SAIDA.parent.mkdir(parents=True, exist_ok=True)` antes da gravação.

## Observações sem dedução

- **Tolerâncias** (linhas 31-34, 286, 311, 318). São informativas: `1e-6` absoluto para grandezas de ordem 0,03 a 12 detecta qualquer erro de fórmula. Estão mais frouxas do que o método permite em três pontos: `Y`, `L_A`, `s` e `excedente` vêm só da bisseção e atingem `1e-12`; `a_0` e o ideal atingem cerca de `1e-8` e são conferidos a `1e-5`; o termo `+ 1e-5` de `tol_grade` é desnecessário (o erro da varredura é no máximo um passo, e o ruído da seção áurea é da ordem de `1e-8`). Sugestão: `1e-10` para as quatro grandezas da bisseção, `1e-6` para `a_0` e para o ideal, `tol_grade = 1.5 * passo + 1e-7`.
- **Margem da comparação de `w_A` e `d_A`.** O pior caso é `a = 0.95`, `theta = 0`: excedente 2,478 e `L_A` 0,130. O teste isolado deu erro da seção áurea de até `1.5e-8` para essa escala, o que leva a erro de cerca de `1e-7` em `w_A` e `d_A`, contra tolerância `1e-6`. Há margem, mas ela encolhe se a grade for estendida para `a` mais perto de 1.
- **Constante sem nome**: a folga `1e-12` da linha 211.
- **Estilo**: `rodar` tem cerca de 95 linhas e mistura cálculo, conferência e formatação; `aliquotas_fechadas` devolve `dict[str, float | str]` e obriga as conversões `float(...)` das linhas 311, 320 e 322 (uma `NamedTuple` resolveria); linhas 25 e 294-297 passam de 99 colunas; as docstrings não seguem o formato Google (sem `Args`/`Returns`); o relatório gerado sai sem acentos, ao contrário dos demais arquivos de `quality_reports/`.
- **Desempenho**: cerca de 1,9 milhão de avaliações de `oposicao` em Python puro. Estimo alguns segundos. A varredura em grade é uma escolha deliberada para não supor que o conjunto viável seja um intervalo, e a mantive.

## Respostas às sete perguntas de domínio

**(a) `economia_numerica` resolve a economia sem usar as formas fechadas?** Sim. `Y` sai da bisseção sobre o excesso de demanda por serviços (linhas 99-106), `L_A`, `s` e o excedente são recalculados a partir de `Y`, e a parcela dos trabalhadores sai da maximização do produto de Nash. O extremo superior do intervalo, `1 / (1 - alpha)`, é o valor de `Y` em `a = 1` e serve só de cota. Ressalva sobre o alcance: os dois lados da comparação partem das mesmas condições de equilíbrio (preço-limite `p_A = 1`, gasto `alpha * Y`, base do imposto). A comparação atesta a álgebra a partir dessas condições; um erro nas próprias condições passaria nos dois lados e só a verificação analítica independente (seção 9 da nota) pode pegá-lo.

**(b) A barganha de Nash está como na seção 3?** Sim. `produto_nash(x) = x * (excedente - x - theta * excedente)` (linhas 116-118): ganho dos trabalhadores `x - 0`, ganho do proprietário `(excedente - x) - theta * excedente`, expoentes iguais, domínio `[0, (1 - theta) * excedente]`. O máximo é `beta * excedente`.

**(c) As duas funções de oposição traduzem as condições da seção 5?** Sim. O custo mínimo de gerar oposição `Z` é `Z**2 / (2 * M_A)`, logo a maior oposição que o grupo aceita é `sqrt(2 * M_A * L_A * V_A)`, cortada em `L_A * d_A` pelo limite `e <= 1`. Exigir `min(disposto, limite_fisico) >= G` equivale às duas condições da nota. A federação única usa `L_A * V_A + s * V_S` (com o termo de $A$ podendo ser negativo, como na nota), a mesma capacidade `M_A` e o mesmo limite físico. Refiz a álgebra das duas formas fechadas: $G^2/(2M_A) = \tau^2 \rho c L_A/2$, que dá $2(Y - w_A)/(Y + c\rho)$ e $2\Pi/(Y + L_A c\rho)$; o limite físico dá $\beta/(1-\beta)$. As linhas 223-224 e 220 conferem.

**(d) `aliquota_sustentada_numerica` acha a maior alíquota defendida? As tolerâncias informam?** A função devolve o maior ponto da grade em `[0, ideal]` que passa no teste de dissuasão, com resolução `ideal / 40000`, sem supor intervalo. É a alíquota de equilíbrio $\tau^*$ da seção 5, e a docstring diz isso corretamente. As tolerâncias de `conferir` são informativas (ver "Observações sem dedução"); o que limita a informação é a cobertura (M2), porque em 23 das 48 comparações de alíquota o resultado é o ideal, zero, ou o caso degenerado.

**(e) Há checagem circular?** Nenhuma forma fechada é comparada consigo mesma. Duas ressalvas: a comparação de `s` usa `1 - L_A` dos dois lados e repete a de `L_A` (m2); a "identidade do peso morto" é o resíduo da bisseção multiplicado por `tau` (M1, item 4).

**(f) Bugs de método numérico?** Não encontrei.

- Bisseção: mantém `f(lo) <= 0 < f(hi)`; os três usos têm o sinal certo nos extremos. Economia: `excesso(1) = -a * alpha <= 0` e `excesso(1/(1-alpha)) = alpha * (1 - a)/(1 - alpha) > 0`. `a_m`: `0.5 - L_A` é crescente em `a`, vale `-0.25` em 0 e cerca de `+0.497` em 0,999. `a_0`: ver m5.
- Seção áurea: a atualização das linhas 73-80 é a padrão para máximo; o empate vai para o ramo `else`, correto para função unimodal. Os três objetivos são parábolas côncavas.
- `a = 0`: `f(lo)` é exatamente `0.0` (as duas parcelas são o mesmo número de ponto flutuante), a bisseção devolve `1 + O(1e-14)`; `excedente` é exatamente `0.0` porque `(1.0 - 0.0) * alpha * y` e `alpha * y` coincidem; `teto = 0` cai na guarda da linha 120; lucro, prêmio e `d_A` são zero; `emprego_a` é 0,75, sem divisão por zero. O ideal numérico sai do canto como cerca de `3e-10` (confirmado no teste isolado), o que é absorvido pelas tolerâncias e pela guarda `TAU_MINIMO`.
- Perto de `a_0`: a grade não tem ponto próximo de `a_0` (0,667 e 0,889), então o regime de teto pequeno e positivo não é exercitado. Se o teto for menor que um passo da grade, a varredura devolve 0 e a fórmula um número menor que o passo; a tolerância cobre.
- Divisão por zero: não há para `a < 1` e `theta < 1`.

**(g) O bloco de pagamentos laterais testa o que os comentários dizem?** Testa o que os comentários dizem e menos do que a seção 7 afirma. Ver M1.

## Verificado e correto

- Formas fechadas da seção 2 (`Y`, `L_A`, `s`, excedente), rederivadas à mão a partir do equilíbrio de serviços, e a equivalência com a identidade da renda $Y = 1 + \Sigma$.
- Barganha: máximo em $\beta\Sigma$; `lucro = (1 - beta) * excedente`; `w_A = 1 + beta * a / (1 - a)`; `d_A = (lucro - theta * excedente) / L_A` é calculado por caminho distinto de `w_A - 1` e só coincide com ele na solução de Nash.
- `transferencia`, `interesse` e o ideal $\max\{0, 1 - y/Y\}$ (condição de primeira ordem $-y + (1 - \tau)Y = 0$).
- `renda_do_mediano`: $A$ é maioria com desigualdade estrita `L_A > 0.5`, como na nota.
- Custo mínimo de dissuasão $G^2/(2M_A)$ e limite $G \le L_A d_A$; formas fechadas dos dois tetos e do limite físico.
- Limiares: `a_m = (2 * alpha - 1) / alpha` e `a_0 = (alpha - beta) / (alpha * (1 - beta))`; em `theta = 0` os dois valem 2/3.
- A fórmula de $M_A$ da nota, que o script não usa: $L_A (w_A - 1)^2 / c$ dá $\beta^2 a^2 \alpha / (c(1-a)(1-a\alpha))$.
- Comparações numérico contra fechado usam `num` de um lado e `fec` do outro (linhas 301-302, 309, 313-316).
- Caminho de saída relativo ao arquivo; gravação em `quality_reports/`; sem aleatoriedade; só biblioteca padrão.
- Cabeçalho e linhas da tabela com 11 colunas cada.

## Valores esperados (contas à mão a partir das fórmulas fechadas da nota)

Servem para conferir a primeira execução. `alpha = 0.75`, `c = 1`. O valor numérico pode ficar até um passo de grade (no máximo `1.6e-5`) abaixo.

Limiares: `a_m = 0.6667` nos dois painéis; `a_0 = 0.6667` em `theta = 0` e `0.8889` em `theta = 0.5`.

**theta = 0** ($\beta = 0{,}5$, $\rho = 1$, limite físico 1)

| a | Mediano | Ideal do mediano | Teto três grupos | Teto federação | Sustentada, três grupos | Sustentada, federação | Termo ativo (três / federação) |
|---|---|---|---|---|---|---|---|
| 0.0 | A | 0 | 0 | 0 | 0 | 0 | degenerado |
| 0.1 | A | 0.0236 | 0.0245 | 0.0448 | 0.0236 | 0.0236 | ideal / ideal |
| 0.2 | A | 0.0438 | 0.0473 | 0.0938 | 0.0438 | 0.0438 | ideal / ideal |
| 0.3 | A | 0.0589 | 0.0664 | 0.1475 | 0.0589 | 0.0589 | ideal / ideal |
| 0.4 | A | 0.0667 | 0.0784 | 0.2069 | 0.0667 | 0.0667 | ideal / ideal |
| 0.5 | A | 0.0625 | 0.0769 | 0.2727 | 0.0625 | 0.0625 | ideal / ideal |
| 0.6 | A | 0.0375 | 0.0484 | 0.3462 | 0.0375 | 0.0375 | ideal / ideal |
| 0.7 | S | 0.5250 | 0 | 0.4286 | 0 | 0.4286 | sem interesse / dissuasão |
| 0.8 | S | 0.6000 | 0 | 0.5217 | 0 | 0.5217 | sem interesse / dissuasão |
| 0.85 | S | 0.6375 | 0 | 0.5730 | 0 | 0.5730 | sem interesse / dissuasão |
| 0.9 | S | 0.6750 | 0 | 0.6279 | 0 | 0.6279 | sem interesse / dissuasão |
| 0.95 | S | 0.7125 | 0 | 0.6867 | 0 | 0.6867 | sem interesse / dissuasão |

**theta = 0.5** ($\beta = 0{,}25$, $\rho = 9$, limite físico 0,3333)

| a | Mediano | Ideal do mediano | Teto três grupos | Teto federação | Sustentada, três grupos | Sustentada, federação | Termo ativo (três / federação) |
|---|---|---|---|---|---|---|---|
| 0.0 | A | 0 | 0 | 0 | 0 | 0 | degenerado |
| 0.1 | A | 0.0493 | 0.0106 | 0.0159 | 0.0106 | 0.0159 | dissuasão / dissuasão |
| 0.2 | A | 0.0969 | 0.0224 | 0.0352 | 0.0224 | 0.0352 | dissuasão / dissuasão |
| 0.3 | A | 0.1420 | 0.0356 | 0.0590 | 0.0356 | 0.0590 | dissuasão / dissuasão |
| 0.4 | A | 0.1833 | 0.0502 | 0.0891 | 0.0502 | 0.0891 | dissuasão / dissuasão |
| 0.5 | A | 0.2188 | 0.0660 | 0.1286 | 0.0660 | 0.1286 | dissuasão / dissuasão |
| 0.6 | A | 0.2438 | 0.0819 | 0.1824 | 0.0819 | 0.1824 | dissuasão / dissuasão |
| 0.7 | S | 0.5250 | 0.0940 | 0.2603 | 0.0940 | 0.2603 | dissuasão / dissuasão |
| 0.8 | S | 0.6000 | 0.0870 | 0.3830 | 0.0870 | 0.3333 | dissuasão / limite físico |
| 0.85 | S | 0.6375 | 0.0582 | 0.4752 | 0.0582 | 0.3333 | dissuasão / limite físico |
| 0.9 | S | 0.6750 | 0 | 0.6045 | 0 | 0.3333 | sem interesse / limite físico |
| 0.95 | S | 0.7125 | 0 | 0.7991 | 0 | 0.3333 | sem interesse / limite físico |

"Teto" é a fórmula de dissuasão antes do corte pelo limite físico e pelo ideal. O script atual só imprime as colunas "Sustentada".

## Teste isolado das rotinas genéricas

Copiei `bissecao` e `secao_aurea_max` do script, sem alteração de lógica, e as testei em funções genéricas com `python3 -I -c`. Nenhuma função do modelo foi executada.

```python
import math

def bissecao(f, lo, hi, tol=1e-13, max_iter=500):
    f_lo, f_hi = f(lo), f(hi)
    if f_lo > 0 or f_hi < 0:
        raise ValueError("sem troca de sinal")
    for _ in range(max_iter):
        meio = 0.5 * (lo + hi)
        if f(meio) <= 0:
            lo = meio
        else:
            hi = meio
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)

def secao_aurea_max(f, lo, hi, tol=1e-9, max_iter=500):
    if hi - lo < tol:
        return 0.5 * (lo + hi)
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
        if hi - lo < tol:
            break
    return 0.5 * (lo + hi)

# 1. parabola x(T - x), maximo em T/2
for T in (7.5e-7, 0.04, 0.6, 1.0, 1.24, 2.48, 3.0):
    x = secao_aurea_max(lambda x: x * (T - x), 0.0, T)
    print("parabola T=%g erro_abs=%.3e erro_rel=%.3e" % (T, x - T / 2, (x - T / 2) / T))
# 2. maximo de canto (funcao decrescente em [0, 1])
print("canto: %.3e" % secao_aurea_max(lambda t: -t - 0.5 * t * t, 0.0, 1.0))
# 3. quadratica concava com maximo interior em 0.6
print("interior: %.3e" % (secao_aurea_max(lambda t: 2.0 + 1.5 * t - 1.25 * t * t, 0.0, 1.0) - 0.6))
# 4. bissecao com raiz na borda inferior e f(lo) == 0
print("borda: %.3e" % (bissecao(lambda v: v - 1.0, 1.0, 4.0) - 1.0))
# 5. bissecao em funcao linear crescente
print("linear: %.3e" % (bissecao(lambda v: 0.925 * v - 1.0, 1.0, 4.0) - 1.0 / 0.925))
# 6. bissecao em funcao nao monotona com uma unica troca de sinal no intervalo
print("nao monotona: %.3e" % (bissecao(lambda v: v * (v - 0.6), 1e-6, 0.999) - 0.6))
```

Saída:

```
parabola T=7.5e-07 erro_abs=-1.699e-10 erro_rel=-2.266e-04
parabola T=0.04 erro_abs=-2.288e-10 erro_rel=-5.721e-09
parabola T=0.6 erro_abs=-1.812e-09 erro_rel=-3.020e-09
parabola T=1 erro_abs=-5.158e-10 erro_rel=-5.158e-10
parabola T=1.24 erro_abs=-1.430e-09 erro_rel=-1.153e-09
parabola T=2.48 erro_abs=-3.162e-09 erro_rel=-1.275e-09
parabola T=3 erro_abs=-1.480e-08 erro_rel=-4.932e-09
canto: 3.188e-10
interior: -6.340e-10
borda: 4.263e-14
linear: -2.864e-14
nao monotona: -1.876e-14
```

Leitura: a seção áurea erra no máximo `1.5e-8` em escalas de ordem 1, coerente com o comentário da linha 32; com intervalo de largura `7.5e-7` o erro relativo sobe a `2.3e-4` (m6); no máximo de canto devolve `3e-10` em vez de zero; a bisseção acerta a `1e-13` nos três casos, inclusive com raiz na borda e com função não monótona.

## Observações sobre a nota (não entram na nota do script)

Surgiram ao confrontar o script com a nota. Ficam para o autor da nota e para a verificação analítica independente.

- **N1. Resultado 3 em `theta = 0`.** A nota diz que, com a federação única, "a alíquota sustentada cresce com $a$ até o teto". O teto $\bar\tau_U(a) = 2(1-\beta)a\alpha / (1 + \alpha(1-a)c\rho)$ é crescente. A alíquota de equilíbrio $\min\{\text{ideal do mediano}, \bar\tau_U\}$, que é o que a coluna "Sustentada, federação única" traz, não é monótona em `theta = 0`: pelas contas à mão, 0,0667 em `a = 0.4`, 0,0625 em `a = 0.5`, 0,0375 em `a = 0.6` e 0,4286 em `a = 0.7`. Para `a < a_m` ela coincide com a coluna de três grupos, porque nas duas o termo ativo é o ideal do mediano $A$. A tabela gerada vai parecer contradizer o Resultado 3 tal como redigido. O Resultado 3 vale para o teto, e vale para a alíquota de equilíbrio no painel `theta = 0.5`.
- **N2. Resultado 2 em `theta = 0`.** No painel `theta = 0` com `c = 1`, a corcova antes de `a_m` é o ideal do mediano $A$, $1 - w_A/Y$; a restrição de dissuasão está frouxa em todo esse trecho ($c\rho \le Y$). O jogo de dissuasão só determina a alíquota depois de `a_m`, onde a leva a zero. A corcova produzida pela dissuasão aparece no painel `theta = 0.5`.
- **N3. Seção 7.** "$V_S > 0$ para $\tau > 0$" vale para $\tau < 2(1 - 1/Y) = 2a\alpha$. A condição cobre toda alíquota até o ideal do mediano de serviços, $a\alpha$, e portanto toda alíquota relevante no equilíbrio, mas a frase precisa da qualificação.
- **N4. Seção 1, critério 1.** O critério fala em "subida seguida de queda da capacidade agregada". Pela fórmula da seção 3, $M_A$ é crescente em todo $[0,1)$ e diverge quando $a \to 1$ (seção 11); a queda só existe como descontinuidade em $a = 1$. A coluna "Capacidade M_A" da tabela será monótona, chegando a cerca de 11,8 em `a = 0.95`, `theta = 0`.

## O que não pude verificar

- **Execução.** O script não foi rodado. Não há confirmação em tempo de execução de que ele termina, de quanto demora, nem de que todas as comparações passam. A previsão de que passam vem da leitura e do teste isolado das duas rotinas genéricas.
- **Sintaxe por máquina.** A conferência de sintaxe foi só por leitura; não usei compilador nem `ast.parse`, porque a instrução limitava a execução ao teste de rotinas genéricas copiadas.
- **Valores esperados.** As tabelas acima são contas à mão a partir das fórmulas fechadas, com quatro casas. Não foram calculadas por código.
- **Os passos de modelagem da nota.** Conferi o script contra a nota. Não avaliei se o preço-limite, a demanda Cobb-Douglas, a base do imposto ou o uso de $d_A$ antes do imposto são as escolhas certas; isso cabe à verificação analítica independente da seção 9, cujo arquivo ainda não existe em `quality_reports/`.
- **Arquivo de resultados.** `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-resultados.md` ainda não existe; não há saída para auditar.

## Segunda rodada

**Data**: 2026-12-12
**Método**: leitura estática integral da versão reescrita, com a skill `review-python`, anterior à primeira execução. O script não foi executado nem editado. Cada item da lista de mudanças informada pelo implementador foi conferido no arquivo.
**Versão revisada**: SHA-256 `41f5b3c76a00ba0be6b215e542152c5f4fd552c72e8a38b2170e8269da79db09` (532 linhas).
**Nota (`model/exemplo_capacidade_disruptiva.md`)**: sem alteração desde a primeira rodada.

### Resumo

Os nove achados da primeira rodada foram tratados; oito estão resolvidos e um (m3) está resolvido na substância e pendente na redação de uma frase do relatório. A reescrita não introduziu bug de domínio, de tipo nem de método numérico. As tolerâncias novas não produzem falso alarme nem aprovação vazia nos cinco cenários, e os testes de monotonicidade e de sinal não disparam indevidamente na grade. Restam três problemas menores, todos de registro e diagnóstico.

### Nota geral: A (97/100)

**PODE RODAR**

| # | Severidade | Problema | Dedução |
|---|---|---|---|
| n1 | Minor | A frase de abertura da conferência ainda chama todas as entradas de "comparações entre solução numérica e fórmula fechada"; 60 são identidades contábeis e 220 repetem comparações já feitas (linhas 498-499) | -1 |
| n2 | Minor | Mensagens de falha sem o cenário (linhas 304, 426) e sem o valor de `a` (linhas 441-445) | -1 |
| n3 | Minor | As tabelas dos três cenários de verificação são calculadas e descartadas (linhas 487-489) | -1 |
| | | **Total** | **-3** |

Itens listados na rubrica: nenhuma dedução (sem erro de sintaxe visível na leitura, sem bug de domínio, sem caminho absoluto, anotações de tipo e docstrings em todas as funções, sem aleatoriedade).

### Situação de cada achado da primeira rodada

| Achado | Situação | Evidência no arquivo |
|---|---|---|
| M1. Pagamentos laterais | **Resolvido** | `falhas_pagamentos_laterais` (linhas 290-305) varre 2000 alíquotas em (0, ideal do trabalhador de serviços], exige `v_s > 0.0 and sobra > 0.0`, e é chamada para todo `a > 0` nos cinco cenários (linha 426). A identidade disfarçada saiu; no lugar entrou a identidade da renda, com tipo próprio (linhas 377-379). |
| M2. Cobertura de parâmetros | **Resolvido** | `CENARIOS_EXTRAS` (linhas 35-39) e `analisar_cenario(theta, c, ...)` (linha 341). Conferi que `c` do cenário, e não `C_COORD`, entra em todas as chamadas internas (linhas 381, 382, 388, 393, 394, 410, 411). Com os tetos comparados diretamente, a fórmula de dissuasão de três grupos passa a ser conferida também no painel `theta = 0`, `c = 1`. |
| m1. Tetos, termo ativo, formato | **Resolvido** | Tetos numéricos com `tau_max = 1.0` só para `a > 0` (linhas 409-417), tolerância `2 / TAU_STEPS + 1e-6`; `aliquotas_fechadas` devolve os dois termos, os dois tetos e os dois equilíbrios (linhas 265-274); colunas de teto e "Termo ativo" (linhas 356-359, 431-436); testes de monotonicidade e de sinal (linhas 422-425, 439-445). |
| m2. `s` e `M_A` | **Resolvido** | Linha 171 usa $(1-\alpha)/(1-a\alpha)$; linhas 382-384 comparam `M_A`. |
| m3. Linha de conferência | **Parcial** | Contagem por tipo e por termo ativo presente (linhas 493, 500-502). A frase de abertura (linhas 498-499) mantém a redação antiga. Ver n1. |
| m4. `NaN` | **Resolvido** | Linha 338: `erro <= tol`, falso para `NaN`. |
| m5. Docstring e validação | **Resolvido** | Linha 74; linhas 452-458. |
| m6. Seção áurea e `max_iter` | **Resolvido** | Linhas 94-96 e 110 (tolerância relativa à largura inicial); `for ... else` com `RuntimeError` nas duas rotinas (linhas 86-87, 112-113). Testado em isolamento, abaixo. |
| m7. Falha sem registro | **Resolvido** | Falhas acumuladas (linhas 338, 423-426, 441-445), seção "Falhas" (linhas 512-521), `mkdir` (linha 523), `SystemExit(1)` depois da gravação (linhas 527-528). |

Das observações sem dedução da primeira rodada: tolerâncias apertadas (`TOL_EXATA = 1e-10`, `a_0` e ideal a `1e-6`), `FOLGA_VIAVEL` nomeada, `aliquotas_fechadas` sem `str` no retorno, relatório com acentos, `rodar` dividida. Todas atendidas.

### Respostas às três perguntas da segunda rodada

**(1) Bug novo introduzido pela reescrita?** Não encontrei.

- *Tipos.* `Comparacao` é construída na ordem dos campos (linha 338); as seis assinaturas de chamada de `conferir` têm os seis argumentos na ordem certa; `Counter[str]` e `list[Comparacao]` só aparecem em anotações, que não são avaliadas; `dict[str, float]` da linha 54 exige Python 3.9 ou superior e o ambiente tem 3.15.
- *`a = 0` nos tetos.* Os tetos são pulados e a tabela mostra "n.d." (linhas 409, 428-429). Correto: com lucro zero toda alíquota passa no teste da linha 245.
- *`a = 0` no equilíbrio.* A varredura corre em `[0, ideal_num]` com `ideal_num` da ordem de `3e-10` (máximo de canto da seção áurea), todos os pontos passam, e o resultado, cerca de `3e-10`, é comparado com 0 à tolerância `1e-6`. Passa. É uma aprovação sem conteúdo, restrita a esse ponto, e fica contada como "ideal do mediano" (ver o1).
- *Rótulos de termo ativo.* `restricao_ativa` (linhas 277-287) devolve o termo que de fato decide em todos os 120 pontos (60 por arranjo). Conferi à mão cada ponto dos cinco cenários, inclusive os dois quase empates: federação em `(0, 4)`, `a = 0.2` (ideal 0,04375 contra dissuasão 0,04412, rótulo "ideal do mediano") e federação em `(0.5, 0.25)`, `a = 0.2` (dissuasão 0,09574 contra ideal 0,09688, rótulo "dissuasão"). Como $a_0 \ge a_m$ para todo $\beta \le 1/2$, não existe ponto com $A$ mediano e $w_A \ge Y$, e o rótulo "sem interesse" só aparece com mediano de serviços. Na federação o rótulo "sem interesse" é inalcançável para `a > 0`.
- *Tolerância de `M_A`* (linha 384). O erro relativo de `M_A` é quatro vezes o erro relativo do maximizador da seção áurea, porque $M_A \propto d_A^2$ e o intervalo da barganha tem largura $2\beta\Sigma$; essa razão não depende de `c` nem de `theta`. O teste isolado deu erro relativo máximo de `8.0e-9` em 4000 larguras, logo erro relativo de `M_A` até `3.2e-8`. A tolerância é `1e-6 * max(1, M_A)`, relativa de `1e-6` ou mais. Em `(0.8, 0.01)`, `a = 0.95`: `M_A = 47,09`, tolerância `4.7e-5`, erro esperado até `1.5e-6`. Margem de cerca de 30 vezes em todos os cenários. No extremo oposto, o menor `M_A` da grade é `5.6e-4` (`a = 0.1` em `(0, 4)` e em `(0.5, 1)`), onde a tolerância absoluta `1e-6` equivale a 0,18% do valor: informativa para erro de fórmula.
- *Tolerância do equilíbrio* (linha 395). O valor numérico é o maior ponto da grade abaixo do teto, com passo `ideal_num / 20000`; o erro fica em `[0, passo)` mais ruído da ordem de `1e-8`, contra tolerância `1.5 * passo + 1e-6`. Quando o ideal decide, o erro é o do ideal (até `2.4e-8` no teste isolado). Não há falso alarme. A tolerância é no máximo `5.4e-5` (ideal 0,7125) e cai para `2.8e-6` onde o equilíbrio é pequeno (por exemplo `(0, 4)`, `a = 0.1`, equilíbrio 0,01005): informativa.
- *Demais tolerâncias.* `Y`, `L_A`, `s`, `excedente` e a identidade da renda têm erro da ordem de `1e-13` contra `1e-10`. `w_A` e `d_A` têm erro até `8e-9 * (1 - theta) * excedente / L_A` contra `1e-6 / L_A`: margem de 50 vezes no pior ponto. `a_m` tem erro da ordem de `1e-13` contra `1e-9`. `a_0` tem erro até `1.1e-8` contra `1e-6`. Tetos: erro abaixo de um passo (`5e-5`) contra `1.01e-4`.
- *Convergência.* A seção áurea para em 44 iterações (46 avaliações no teste) e a bisseção em 45, contra `max_iter = 500`; os `RuntimeError` novos não disparam.

**(2) Cada achado anterior está resolvido?** Ver a tabela acima: oito resolvidos, m3 parcial.

**(3) Os testes de monotonicidade e de sinal podem dar falso alarme?** Não, em nenhum dos cinco cenários.

- *`M_A` crescente* (linha 440): a forma fechada é estritamente crescente em `a`; os saltos entre pontos vizinhos da grade são ordens de grandeza maiores que o ruído relativo de `3.2e-8`.
- *Teto da federação não decrescente* (linha 442): o termo de dissuasão, $2(1-\beta)a\alpha / (1 + \alpha(1-a)c\rho)$, é crescente em `a` para qualquer `(theta, c)`, e o mínimo com uma constante preserva a ordem. O arredondamento para a grade também preserva. No patamar do limite físico o valor numérico é estável: 1/3 cai entre os pontos 6666 e 6667 da grade e 1/9 entre 2222 e 2223, a mais de `1e-5` de qualquer ponto, contra ruído de `1e-8`. A folga de um passo cobre o restante.
- *Ideal do trabalhador de serviços crescente* (linha 444): $1 - 1/Y$ com $Y$ crescente.
- *Sinal do teto de três grupos* (linhas 422-425). Antes de `a_0` o teste exige teto acima de `1e-4`; o menor teto da grade, nos cinco cenários, é cerca de 0,0100 (`(0, 4)`, `a = 0.1`), cem vezes o limite. Depois de `a_0` o teste exige zero exato: com $w_A > Y$ o interesse de $A$ é negativo, a oposição é zero e o primeiro ponto positivo da grade tem ganho do proprietário de pelo menos `2e-5`, muito acima de `FOLGA_VIAVEL`; o resultado é `0.0` exato. Nenhum ponto da grade fica perto de `a_0` (0,667; 0,889; 0,963). Em `(0.8, 0.01)` todos os pontos estão antes de `a_0`.
- *Pagamentos laterais* (linha 303): para `a > 0`, `sobra / tau` vale pelo menos $s(Y-1) \ge 0{,}022$ e $V_S / \tau \ge (Y-1)/2 \ge 0{,}04$; sem risco de falso alarme.

### Problemas novos

#### n1. Frase de abertura da conferência (linhas 498-499) — Minor, -1

**O que está errado.** O relatório dirá "840 comparações entre solução numérica e fórmula fechada" (5 cenários × 168). Desse total, 60 são a identidade da renda, que compara dois lados numéricos. Outras 220 são repetição exata: economia, barganha, identidade, ideal do mediano e limiares não dependem de `c`, e os cenários `(0, 4)` e `(0.5, 0.25)` refazem as mesmas contas dos painéis `theta = 0` e `theta = 0.5` (110 comparações cada). A contagem por tipo da linha 500 atenua o problema, mas a frase continua imprecisa.

**Correção sugerida.** Trocar as linhas 498-499 por

```python
    linhas.append(f"- {len(registro)} comparações registradas, detalhadas por tipo abaixo; "
                  f"{len(reprovadas)} fora da tolerância.")
    linhas.append("- Economia, barganha, identidade contábil, ideal do mediano e limiares não "
                  "dependem de c: nos cenários de verificação com theta = 0 e theta = 0,5 essas "
                  "comparações repetem as dos painéis.")
```

Alternativa que elimina a repetição e amplia a cobertura: usar valores de `theta` distintos dos painéis nos cenários de verificação, por exemplo `(0.25, 4.0)` e `(0.6, 0.25)`. Nos dois, $c\rho > Y$ em toda a grade com $A$ mediano (11,1 e 4,0 contra $Y \le 1{,}82$), de modo que a dissuasão de três grupos continua ativa antes de `a_m`. Não refiz à mão a classificação ponto a ponto desses dois cenários.

#### n2. Mensagens de falha sem identificação (linhas 304, 426, 441-445) — Minor, -1

**O que está errado.** A mensagem de `falhas_pagamentos_laterais` traz `a` e `tau`, sem `theta`; com cinco cenários, uma falha não identifica onde ocorreu. As três mensagens de monotonicidade trazem "posição i" no lugar do valor de `a`.

**Correção sugerida.** Linha 426:

```python
            falhas.extend(f"{texto} ({etiqueta})" for texto in falhas_pagamentos_laterais(num))
```

Para a monotonicidade, guardar os valores de `a` numa lista `serie_a` (acrescentar `serie_a.append(a)` junto às linhas 418-420) e escrever, por exemplo,

```python
            falhas.append(f"M_A nao crescente ({etiqueta}), entre a={serie_a[i - 1]} e a={serie_a[i]}")
```

#### n3. Tabelas dos cenários de verificação descartadas (linhas 487-489) — Minor, -1

**O que está errado.** `analisar_cenario` devolve a tabela de cada cenário extra e `rodar` a joga fora; o relatório guarda só o nome do cenário. A regra do projeto pede todo resultado numérico em disco, e sem as tabelas não se audita, por cenário, qual termo decidiu em cada ponto (a contagem da linha 501 soma os cinco cenários).

As duas opções:

- **Gravar as tabelas num apêndice do relatório.** Ganha o registro completo e a possibilidade de conferir a tabela de rótulos esperados abaixo cenário a cenário. Custa cerca de 50 linhas a mais no arquivo de resultados que a nota cita.
- **Manter como está.** O relatório fica restrito aos dois painéis da nota. Perde-se o registro dos números dos cenários de verificação; para vê-los seria preciso alterar o script.

Recomendo a primeira.

**Correção sugerida.** Trocar as linhas 483-490 por

```python
    linhas.append("## Apêndice: cenários só de verificação")
    linhas.append("")
    linhas.append("Não entram na nota. Servem para conferir as fórmulas com c diferente de 1 "
                  "e com o limite físico ativo.")
    linhas.append("")
    for theta, c in CENARIOS_EXTRAS:
        linhas.append(f"### theta = {theta}, c = {c}")
        linhas.append("")
        linhas.extend(analisar_cenario(theta, c, registro, falhas, rotulos))
```

Para a conferência ficar antes do apêndice, basta guardar as linhas do apêndice numa lista separada e anexá-la depois da seção "Falhas".

### Observações sem dedução

- **o1. Rótulo em `a = 0`** (linhas 279-280). Com ideal nulo a função devolve "ideal do mediano". Dez dos 33 equilíbrios que serão contados como "ideal do mediano" são esse ponto degenerado, em que a comparação passa sem testar nada. Sugestão: `return "ideal nulo (a = 0)"` no primeiro ramo.
- **o2. Segunda afirmação da seção 7.** "$\tau\Pi - (L_A V_A + sV_S) = \tau^2 Y/2 > 0$" fica verificada por meio da identidade da renda, que a implica para toda alíquota. Para testá-la nos próprios termos, acrescentar à condição da linha 303: `and tau * eco["lucro"] > eco["L_A"] * interesse(tau, eco["w_A"], eco["Y"]) + eco["s"] * v_s`.
- **o3. `pior` com `NaN`** (linha 494). Se alguma comparação tiver erro `NaN`, o `max` devolve um item arbitrário. A falha continua registrada em `reprovadas`; só a linha "Pior caso" ficaria sem sentido. Sugestão: `key=lambda item: -1.0 if math.isnan(item.erro) else item.erro / item.tol`.
- **o4. Formato de corcova (Resultado 2).** O script testa o sinal do teto em torno de `a_0`, e não a forma (sobe e depois desce). Um teste de unimodalidade teria de ser fraco: em `(0.8, 0.01)` o teto de três grupos fica no patamar do limite físico de `a = 0.2` a `a = 0.95`.
- **o5. Tolerância dos tetos.** `1.01e-4` absoluto é cerca de 1% dos menores tetos (0,010). Erros de fórmula de ordem 1 são detectados; nesses pontos a comparação do equilíbrio, com tolerância de `3e-6`, é a mais apertada.
- **o6. Estilo.** Linhas 93, 304, 423, 445 e 500 passam de 99 colunas.
- **o7. Custo.** Cerca de 4,6 milhões de avaliações de `oposicao` (46 varreduras de 20001 pontos por cenário). Estimo de 10 a 20 segundos.

### Contagens esperadas (classificação à mão, para conferir a primeira execução)

Total de entradas: 840. Por tipo: barganha 180; capacidade 60; economia 240; equilibrio: dissuasão 44; equilibrio: ideal do mediano 33; equilibrio: limite físico 29; equilibrio: sem interesse 14; ideal do mediano 60; identidade contabil 60; limiar 10; teto de dissuasao 110.

Termo ativo no equilíbrio, por cenário (12 pontos cada):

| Cenário `(theta, c)` | Três grupos | Federação única |
|---|---|---|
| `(0, 1)` | ideal 7; sem interesse 5 | ideal 7; dissuasão 5 |
| `(0.5, 1)` | ideal 1; dissuasão 9; sem interesse 2 | ideal 1; dissuasão 7; limite físico 4 |
| `(0, 4)` | ideal 1; dissuasão 6; sem interesse 5 | ideal 6; dissuasão 6 |
| `(0.5, 0.25)` | ideal 1; dissuasão 9; sem interesse 2 | ideal 5; dissuasão 2; limite físico 5 |
| `(0.8, 0.01)` | ideal 2; limite físico 10 | ideal 2; limite físico 10 |
| **Soma** | ideal 12; dissuasão 24; limite físico 10; sem interesse 14 | ideal 21; dissuasão 20; limite físico 19 |

Em cada cenário, "ideal" inclui o ponto `a = 0`. Os valores das colunas de teto e de equilíbrio dos dois painéis da nota são os da seção "Valores esperados" da primeira rodada; com `TAU_STEPS = 20000` o teto numérico pode ficar até `5e-5` abaixo.

### Teste isolado das rotinas alteradas

`bissecao` e `secao_aurea_max` copiadas da versão nova, sem alteração de lógica, testadas em funções genéricas com `python3 -I -c`. Nenhuma função do modelo foi executada.

```python
import math

def bissecao(f, lo, hi, tol=1e-13, max_iter=500):
    f_lo, f_hi = f(lo), f(hi)
    if f_lo > 0 or f_hi < 0:
        raise ValueError("sem troca de sinal")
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

def secao_aurea_max(f, lo, hi, tol_rel=1e-9, max_iter=500):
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

# 1. parabola x(T - x) em [0, T], maximo em T/2: pior erro relativo em 4000 larguras de 1e-7 a 4
pior = 0.0
for i in range(4000):
    T = 1e-7 * (4e7) ** (i / 3999.0)
    x = secao_aurea_max(lambda x: x * (T - x), 0.0, T)
    pior = max(pior, abs(x - T / 2) / T)
print("parabola: pior erro relativo ao intervalo = %.3e" % pior)
for T in (7.5e-7, 1.5e-7, 0.4957, 2.48, 3.0):
    x = secao_aurea_max(lambda x: x * (T - x), 0.0, T)
    print("parabola T=%g erro_rel=%.3e" % (T, (x - T / 2) / T))
# 2. quadratica concava q(t) = y + (Y - y) t - Y t^2 / 2 em [0, 1], maximo em max(0, 1 - y/Y)
pior = 0.0
for i in range(41):
    for j in range(61):
        y = 1.0 + 0.02 * i
        Y = 1.0 + 0.05 * j
        t = secao_aurea_max(lambda t: y + (Y - y) * t - 0.5 * Y * t * t, 0.0, 1.0)
        pior = max(pior, abs(t - max(0.0, 1.0 - y / Y)))
print("quadratica: pior erro absoluto = %.3e" % pior)
# 3. maximo de canto e intervalo degenerado
print("canto: %.3e" % secao_aurea_max(lambda t: -t - 0.5 * t * t, 0.0, 1.0))
print("degenerado: %r" % secao_aurea_max(lambda t: t, 0.0, 0.0))
# 4. numero de avaliacoes ate parar
n = [0]
def g(t):
    n[0] += 1
    return t * (1.0 - t)
secao_aurea_max(g, 0.0, 1.0)
print("avaliacoes da secao aurea: %d" % n[0])
# 5. bissecao: borda com f(lo) == 0, linear, nao monotona; numero de avaliacoes
print("borda: %.3e" % (bissecao(lambda v: v - 1.0, 1.0, 4.0) - 1.0))
print("linear: %.3e" % (bissecao(lambda v: 0.925 * v - 1.0, 1.0, 4.0) - 1.0 / 0.925))
print("nao monotona: %.3e" % (bissecao(lambda v: v * (v - 0.6), 1e-6, 0.999) - 0.6))
m = [0]
def h(v):
    m[0] += 1
    return v - 2.5
bissecao(h, 1.0, 4.0)
print("avaliacoes da bissecao: %d" % m[0])
```

Saída:

```
parabola: pior erro relativo ao intervalo = 7.981e-09
parabola T=7.5e-07 erro_rel=-9.099e-10
parabola T=1.5e-07 erro_rel=-2.579e-09
parabola T=0.4957 erro_rel=-1.791e-09
parabola T=2.48 erro_rel=-1.153e-09
parabola T=3 erro_rel=-4.886e-09
quadratica: pior erro absoluto = 2.379e-08
canto: 3.188e-10
degenerado: 0.0
avaliacoes da secao aurea: 46
borda: 4.263e-14
linear: -2.864e-14
nao monotona: -1.876e-14
avaliacoes da bissecao: 47
```

Leitura: com a tolerância relativa, o erro do maximizador fica abaixo de `8e-9` da largura em todas as escalas, inclusive em `7.5e-7`, onde a versão anterior errava `2.3e-4`. Na quadrática com o formato do problema do ideal, o pior erro absoluto é `2.4e-8`. As duas rotinas param muito antes de `max_iter`.

### Pendências na nota (fora da nota do script)

N1 a N4 da primeira rodada continuam abertas, porque a nota não mudou. A tabela nova ajuda em N1: a coluna "Teto, federação única" mostra a grandeza para a qual o Resultado 3 vale, e a coluna "Equilíbrio, federação única" do painel `theta = 0` mostrará a queda de 0,067 para 0,038 entre `a = 0.4` e `a = 0.6`. O script agora afirma no relatório que `M_A` é crescente, o que coincide com a seção 3 e diverge da redação do critério 1 da seção 1 (N4).

### O que não pude verificar nesta rodada

- **Execução.** O script continua sem ter sido rodado. A previsão de que as 840 comparações e os testes sem fórmula fechada passam vem da leitura, das contas à mão e do teste isolado das duas rotinas.
- **Sintaxe por máquina.** Conferida só por leitura, sem compilador nem `ast.parse`.
- **Contagens e classificação dos rótulos.** Feitas à mão a partir das fórmulas fechadas, ponto a ponto, para os cinco cenários. Não foram calculadas por código.
- **Tempo de execução.** A estimativa de 10 a 20 segundos é uma conta de ordem de grandeza.
- **Arquivo de resultados e verificação analítica independente.** Nenhum dos dois existe ainda em `quality_reports/`.
