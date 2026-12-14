# Revisão de código: `model/verificar_exemplo_substituicao_e_divisao.py`

**Data**: 2026-12-14
**Método**: leitura estática integral com a skill `review-python`, anterior à primeira execução. Revisor distinto do autor do script. O script não foi executado, nem trechos dele, e nenhum arquivo do projeto foi editado. As contas desta revisão foram feitas à mão. A única conferência por máquina foi a análise sintática do arquivo com `ast.parse`, que não executa nada (comando na seção "O que não pude verificar").
**Fonte de verdade do domínio**: `model/exemplo_substituicao_e_divisao.md`, seções 2 a 5.
**Referência de convenções**: `model/verificar_exemplo_capacidade_disruptiva.py` e a revisão dele, `quality_reports/2026-12-11_exemplo-capacidade-disruptiva-revisao-python.md`.
**Rubrica**: `~/.claude/rules/quality-gates.md`, seção "Python Scripts (.py)".
**Versão revisada**: SHA-256 `a320b6a62333008dc2ff8e9063d458010ace18307a72880a03d18d0aed4247a6` (842 linhas).
**Nota conferida**: SHA-256 `fa6f21e181f3fb331edb5f1fedced2a8987d22d718a4b9ddfb78c1e048c8a737`.
**Ambiente**: `python3 --version` devolve 3.15.0; o script exige 3.9 ou superior (`dict[str, float]` avaliado em tempo de execução na linha 61).

## Resumo executivo

O script implementa as primitivas da nota sem erro de domínio que eu tenha encontrado: a economia sai do equilíbrio do mercado de trabalho, a barganha do produto de Nash, a perda de fluxo da escolha do proprietário entre substituir e parar, a oposição da integral em degraus, e o teste de Nash perfil a perfil tem a lógica de desvios correta. As fórmulas fechadas das seções 3.1 a 4.4 estão transcritas corretamente, com uma exceção (a fórmula de $r$ no regime de substituição não é usada). Todos os valores transcritos conferem com o texto da nota; refeitos à mão a partir das fórmulas, conferem também, com uma exceção (N1, abaixo).

Três problemas impedem que a execução sirva de verificação. (C1) No cenário $\chi = 4$, em $a = 0{,}8$, o interesse $Y - w_A$ é nulo, o indicador de alíquota sustentada passa a ser decidido por ruído de arredondamento e `maior_aliquota` muito provavelmente levanta exceção, o que encerra a execução sem gravar relatório. (M1) No cenário de tetos de viabilidade ativos, as frações 0,25 e 0,5 da fronteira superior caem exatamente sobre o teto $e = 1$ quando $K = 4$, e o resultado de duas comparações passa a depender de arredondamento. (M2) A comparação da fronteira superior com equipes repete, por construção, a do grupo unido.

Uma comparação com a nota vai falhar de modo legítimo: o segundo pico de $\bar\tau$ vale 0,10855, que arredonda para 0,1086, e a nota traz 0,1085 (seção "Observações sobre a nota", N1).

## Nota geral: D (65/100)

**NÃO RODAR antes de corrigir C1 e M1.** Pela rubrica, nota abaixo de 80 bloqueia.

Escolha que fica com quem coordena, com os dois lados:

- **Rodar a versão atual**: a execução custa menos de um minuto. Pela análise de C1, o desfecho mais provável é uma exceção no terceiro cenário, sem nenhum arquivo de resultados, nem os dos dois cenários já calculados. Se a exceção não ocorrer, o relatório sai com uma falha legítima (N1) e até duas comparações cujo resultado depende de arredondamento (M1), que teriam de ser reinterpretadas à mão.
- **Corrigir C1, M1 e M2 e submeter a nova rodada de revisão**: segue a prática do projeto de iterar até nota A antes da primeira execução e gera um único arquivo de resultados. As correções de C1 e M1 somam poucas linhas.

Recomendo a segunda.

### Pontuação pela rubrica

Itens listados na rubrica de scripts Python:

| Item da rubrica | Situação | Dedução |
|---|---|---|
| Erro de sintaxe / import falha (-100) | Nenhum; `ast.parse` aceita o arquivo e só há imports da biblioteca padrão | 0 |
| Bug no domínio (-30) | Nenhum encontrado | 0 |
| Caminhos absolutos hardcoded (-20) | Não há; `RAIZ` deriva de `__file__` (linha 58) | 0 |
| Erros-padrão inadequados (-20) | Não se aplica | 0 |
| Seed faltando (-10) | Não se aplica; não há aleatoriedade | 0 |
| Sem type hints (-5) | Todas as 43 funções têm anotações | 0 |
| Resultados não formatados (-5) | Relatório em Markdown com tabelas | 0 |
| Imports desorganizados (-2) | Só biblioteca padrão, em ordem, todos usados | 0 |
| `.apply()` (-2) | Não se aplica | 0 |
| Sem docstrings (-1) | As 38 funções de módulo têm docstring; as 5 internas não | 0 |

Problemas fora da lista, precificados nos patamares da própria rubrica (Crítico -20; Major -5; Minor -1):

| # | Severidade | Problema | Dedução |
|---|---|---|---|
| C1 | Crítico | Exceção muito provável em $\chi = 4$, $a = 0{,}8$; execução termina sem relatório | -20 |
| M1 | Major | Frações 0,25 e 0,5 caem sobre o teto $e = 1$ com $K = 4$; duas comparações dependem de arredondamento | -5 |
| M2 | Major | Verificações vazias ou duplicadas contadas como conferência (fronteira superior com equipes, $r$, desvios do equilíbrio misto, repetições entre cenários) | -5 |
| m1 | Minor | Afirmações da seção 5 da nota sem conferência (limiares escritos, $a_m$, tetos que não restringem, $Y - w_A = 0{,}068$) | -1 |
| m2 | Minor | Em $\chi = 4$ os testes perfil a perfil e o equilíbrio misto não cobrem o regime de substituição; ponto pulado sem registro | -1 |
| m3 | Minor | Parâmetros sem validação | -1 |
| m4 | Minor | Variável morta `razoes_massa`; `nan` impresso na tabela e no resumo | -1 |
| m5 | Minor | `FOLGA_LIMIAR` aplicada a grandezas de unidades diferentes; tolerância absoluta para fronteiras pequenas | -1 |
| | | **Total** | **-35** |

**Nota: 100 - 35 = 65/100, letra D.**

## Problemas críticos

### C1. `maior_aliquota` muito provavelmente levanta exceção em $\chi = 4$, $a = 0{,}8$, e a execução termina sem relatório

**Linhas**: 47 (`TAU_PISO`), 179-202 (`maior_aliquota`, com o `raise` em 191-192), 271-278 (`utilidade` e `interesse`), 622 (chamada no painel), 789-790 e 833-834 (`rodar` sem proteção; a gravação fica depois).

**Erro real.**

**O que acontece.** Com $\chi = 4$ e $\alpha = 0{,}75$, o ponto em que o interesse volta é $a' = (\chi-1)/(\alpha(\chi+1)) = 3/3{,}75 = 0{,}8$, que pertence a `A_GRID`. Ali $Y = 2{,}5$ e $w_A = (1+\chi)/2 = 2{,}5$. Três fatos se combinam:

1. `economia_numerica` obtém $w_A$ da seção áurea. O erro do prêmio chega a 8e-9 da largura do intervalo (medido na revisão de 12/12 do script anterior, mesma rotina), o que dá até 2,4e-8 de erro em $w_A$. O sinal de $Y - w_A$ numérico fica indeterminado, com módulo de no máximo 2,4e-8.
2. `interesse` calcula `(1 - tau) * w + (tau - tau**2 / 2) * y - w`: duas parcelas próximas de 2,5 subtraídas. Entre 2 e 4 os números de ponto flutuante são múltiplos de 4,4e-16, de modo que o resultado sai como -4,4e-16, 0 ou +4,4e-16. O valor verdadeiro em $\tau = 10^{-9}$ tem módulo de no máximo 2,5e-17 (6% de um passo de arredondamento). Para $\tau$ entre 1e-9 e cerca de 1e-8, o sinal calculado de $V_A$ é ruído.
3. A grade de `maior_aliquota` começa em `TAU_PISO = 1e-9` e tem cerca de 45 pontos até 1e-8. Em cada um o indicador é verdadeiro quando $V_A$ calculado sai +4,4e-16, porque o custo do esforço fica abaixo disso (para o grupo unido, 1,4e-18 em $\tau = 10^{-9}$ e 1,4e-16 em $\tau = 10^{-8}$). Pela conta de arredondamento (o resultado é `round(X + s) - round(X)` passos, com $s$ entre -0,31 e 0,31 vindo do arredondamento de `1 - tau`), a probabilidade por ponto é cerca de 8% em $\tau = 10^{-9}$ e cai a zero perto de 1e-8, onde $-\tau^2 Y/2$ já vale -0,28 passo. O número esperado de verdadeiros espúrios é cerca de 2. Um único deles fora do início da grade faz `all(valores[: ultimo + 1])` ser falso, e a linha 192 levanta `RuntimeError`.

Estimo em mais de 80% a chance de a exceção ocorrer. A estimativa trata os erros de arredondamento como uniformes e independentes; o resultado efetivo é determinístico e só a execução o revela. Nos dois desfechos o resultado depende de arredondamento.

O mesmo ruído atinge os quatro indicadores do ponto (`unida`, `sup_equipes`, `inf_equipes`, `inf_massa`), porque todos usam o mesmo `interesse`.

**Consequência.** A exceção sobe por `fronteiras_numericas` (linha 330), `analisar_cenario` (linha 622) e `rodar` (linha 790). `SAIDA.write_text` (linha 834) não é alcançado, e nenhum resultado fica em disco, nem os dos dois cenários já concluídos. Isso contraria a regra do projeto de resultados sempre em disco.

**Correção.** As medidas (a) e (b) são alternativas para a causa; (c) vale em qualquer caso.

(a) Escrever `interesse` sem o cancelamento:

```python
def interesse(tau: float, renda: float, y: float) -> float:
    """Ganho de um trabalhador com a aliquota tau em relacao a aliquota zero.

    Forma sem cancelamento de utilidade(tau) - utilidade(0): tau (Y - renda) - tau^2 Y / 2.
    """
    return tau * (y - renda) - 0.5 * tau * tau * y
```

Ganha: o sinal de $V_A$ passa a seguir o sinal de $Y - w_A$ numérico em qualquer $\tau$. Se $Y - w_A \le 0$, o indicador é falso em toda a grade e a fronteira é 0. Se o ruído deixar $Y - w_A$ positivo (até 2,4e-8), o conjunto verdadeiro é um intervalo inicial que termina antes de 1e-8, e a comparação com a fórmula fechada passa pela tolerância de 1e-6. Perde: o lado numérico passa a usar a mesma expressão algébrica de `ativas_em_equilibrio_fechado` (linha 451). A independência entre os dois lados nesse passo fica reduzida a economias calculadas por caminhos distintos. A expressão é a definição de $V_A$ na seção 3.2 da nota, a uma linha de álgebra da utilidade.

(b) Subir `TAU_PISO` para 1e-6, o mesmo valor de `TAU_MINIMO`. Em $\tau = 10^{-6}$ o termo $-\tau^2 Y/2$ vale -1,25e-12, cerca de 2800 passos de arredondamento, e domina o ruído. Ganha: mudança de uma linha, e `interesse` continua sendo a diferença de utilidades. Perde: fronteiras entre 1e-9 e 1e-6 passam a sair como 0 (a menor fronteira positiva dos seis cenários é cerca de 4,5e-4, em $\chi = 1{,}8$, $K = 4$, $a = 0{,}9$), e a proteção depende de onde a grade começa.

(c) Impedir que uma exceção apague a execução inteira. Em `rodar`:

```python
    for cen in CENARIOS:
        try:
            corpo.extend(analisar_cenario(cen, registro))
        except (RuntimeError, ValueError) as erro:
            conferir_logico(f"cenario {cen.rotulo}: abortado ({erro})", False, "execucao", registro)
            corpo.append(f"Cenario {cen.rotulo}: abortado por excecao: {erro}")
            corpo.append("")
```

O mesmo em torno de `conferir_misto_da_nota` e `conferir_extremos_da_nota`.

Recomendo (a) com (c). A medida (a) elimina a causa; (b) a contorna.

**Complemento.** Depois da correção, as oito comparações de fronteira de $\chi = 4$ em $a = 0{,}7$ e $a = 0{,}8$ comparam zero com zero. Convém registrá-las com um tipo próprio, por exemplo `"fronteira: sem interesse"`, para que a contagem do tipo `fronteira` não as inclua (ver M2).

## Problemas major

### M1. Frações 0,25 e 0,5 da fronteira caem sobre o teto $e = 1$ quando $K = 4$

**Linhas**: 44 (`FRACOES_TAU`), 427-431 (teto numérico, com `FOLGA_VIAVEL`), 457-458 (teto fechado, `esforco <= 1.0`), 685-696 (comparação).

**Erro real** (falha espúria possível, ou aprovação por sorte).

**O que acontece.** No regime de substituição, $j$ equipes ativas precisam de esforço $e_j = \tau K r / j$. Quando o teto de viabilidade determina a fronteira superior, $\bar\tau = 1/r$, e em $\tau = f\,\bar\tau$ o esforço é $e_j = fK/j$. Com $K = 4$, $f = 0{,}25$ dá $e_1 = 1$ e $f = 0{,}5$ dá $e_2 = 1$, exatamente.

Isso ocorre no cenário "só verificação: tetos de viabilidade ativos" ($\chi = 2{,}5$; $c = 0{,}01$; $K = 4$), em $a = 0{,}80$ de `A_GRID_PERFIS`. Contas: $r = 4{,}3333$; termo de dissuasão $1{,}5/(2{,}5 + 0{,}01 \cdot 18{,}78) = 0{,}558$; teto $1/r = 0{,}2308$; a fronteira é o teto. Em $a = 0{,}65$ do mesmo cenário a fronteira é o termo de dissuasão (0,204 contra 0,677) e o problema não aparece. Nos outros cinco cenários o teto não determina a fronteira superior em nenhum ponto de `A_GRID_PERFIS`.

Os dois lados decidem o empate por caminhos diferentes:

- Fórmula fechada (linha 458): `esforco <= 1.0`, com `esforco` igual a 1 a menos de alguns arredondamentos de 1e-16. O sinal do desvio não se prevê à mão.
- Numérico (linhas 427-431): devolve `None` quando `falta(1.0) < -FOLGA_VIAVEL`. Com $\varepsilon$ o erro relativo do prêmio vindo da seção áurea, `falta(1.0)` vale $-0{,}25\,D\,\varepsilon\,(1 - 1/r) \approx -0{,}054\,\varepsilon$ para $j = 1$ e o dobro para $j = 2$. Com $|\varepsilon|$ típico de 1e-9, isso é cerca de 5e-11, acima de `FOLGA_VIAVEL = 1e-11`. A decisão segue o sinal de $\varepsilon$.

As duas decisões vêm de fontes de ruído independentes. Se divergirem, `achado != previsto` e a comparação "perfis de defesa em equilibrio" falha em $f = 0{,}25$ (por causa de $j = 1$), em $f = 0{,}5$ (por causa de $j = 2$), ou nas duas. Se coincidirem, a aprovação é fortuita.

**Correção.** Usar frações que não sejam da forma $j/K$ para $K \in \{2, 3, 4\}$:

```python
# Fracoes fora de {1/4, 1/3, 1/2, 2/3, 3/4, 1}: com a fronteira no teto 1/r, o esforco de j
# equipes ativas e fracao * K / j, que nao pode cair em 1.
FRACOES_TAU: tuple[float, ...] = (0.20, 0.45, 0.90, 1.05)
```

Conferência: com $K = 4$ os esforços são 0,8; 0,4; 0,27; 0,2 para $f = 0{,}2$ e 1,8; 0,9; 0,6; 0,45 para $f = 0{,}45$. Com $K = 3$: 0,6; 0,3; 0,2 e 1,35; 0,675; 0,45. Com $K = 2$: 0,4; 0,2 e 0,9; 0,45. Nenhum vale 1, e o mesmo para 0,9 e 1,05.

### M2. Verificações vazias ou duplicadas contadas como conferência

**Erro real** quanto ao que o relatório afirma ter conferido; os números calculados estão certos.

**(a) Fronteira superior com equipes** (linhas 313-323, 331, 359, 624-625). `defesa_possivel_equipes` testa $D \cdot \min\{1, \sqrt{2V_A/c}\} \ge \tau\Pi$. `defesa_compensa` com massa $L_A$ testa $e = \tau\Pi/D \le 1$ e $V_A \ge \tfrac{c}{2}e^2$. São a mesma desigualdade, calculada com as mesmas chamadas (`perda_de_fluxo(eco, l_a)` e `interesse`). A comparação `sup_equipes` contra a fórmula fechada repete a comparação `unida` nos 48 pontos. O resultado da seção 4.3 da nota, "existe equilíbrio de defesa $\iff \tau \le \bar\tau$", fica conferido só pelos testes perfil a perfil, que localizam a fronteira entre 0,9 e 1,05 de $\bar\tau$ e só entre perfis com $j$ equipes de esforço igual. A coluna "$\bar\tau$ (equipes)" do relatório sugere uma determinação independente a 1e-6.

A função em si está correta como condição necessária: todo equilíbrio de defesa tem $e_k \le \min\{1, \sqrt{2V_A/c}\}$ e $Z \le \ell(K)\max_k e_k$.

Três opções:

- **Varrer com o teste de Nash**: `"sup_equipes": maior_aliquota(lambda tau: bool(ativas_em_equilibrio_numerico(tau, eco, c, k)))`. Ganha uma fronteira superior obtida do jogo das equipes, comparável a 1e-6 (a folga `TOL_PAYOFF` desloca a fronteira em cerca de 1e-9 dividido por $Y - w_A$, no máximo 5e-8). O conjunto é um intervalo inicial, porque o perfil com $\min\{K, n^*\}$ ativas é aprovado em todo $\tau \le \bar\tau$ (nas menores alíquotas da grade `FOLGA_VIAVEL` torna as equipes não pivotais, e o perfil continua aprovado porque o custo ali é menor que `TOL_PAYOFF`). Um cuidado: o indicador precisa exigir também `interesse(tau, ...) > 0`. Sem isso, no ponto de interesse nulo ($\chi = 4$, $a = 0{,}8$) a folga `TOL_PAYOFF` aprovaria perfis enquanto $2{,}6\,\tau^2 \le 10^{-9}$, isto é, até $\tau \approx 2 \cdot 10^{-5}$, e a comparação com a fronteira nula falharia. Custa cerca de 1000 avaliações de `oposicao` por alíquota, contra cerca de 50 em cada um dos outros três indicadores; uma grade inicial mais grossa só para esse indicador (60 pontos, com o refino por bisseção) reduz o acréscimo a um quarto.
- **Acrescentar as frações 0,99 e 1,01** a `FRACOES_TAU`. Ganha resolução de 1% em torno da fronteira com custo desprezível. A fronteira continua sem conferência a 1e-6.
- **Manter e renomear**: tirar `sup_equipes` do tipo `fronteira` e dizer no relatório que é a condição necessária, igual por construção à do grupo unido. Custo zero, sem ganho de verificação.

Recomendo a primeira; a segunda é o mínimo aceitável.

**(b) Fórmula de $r$** (linhas 246 e 228). `economia_fechada` calcula `r = pi / d` nos dois regimes. A fórmula da seção 3.1, $r = 2a/((\chi-1)(1-a)) - 1$, não aparece no script, e a comparação de `r` (48 entradas) repete as de `pi` e `d`. Correção: no ramo de gargalo, `r = 1.0`; no de substituição, `r = 2.0 * a / ((chi - 1.0) * (1.0 - a)) - 1.0`. Conferi à mão que a fórmula da nota equivale a $\Pi/D$.

**(c) Desvios do equilíbrio misto** (linhas 478-490, 713). O teste está correto (resposta 4), e passa por construção. Em $e = 0$ o ganho é $V(1 - q^{K-1}) - (V - \text{custo})$, nulo pela própria definição de $q$. Para $0 < e < $ `sozinha` o ganho é $-\tfrac{c}{2}e^2$; para $e \ge$ `sozinha` é não positivo. A comparação "misto sem desvio puro lucrativo" (35 entradas, uma por ponto) só falharia com erro nos pesos binomiais ou em `oposicao`. A bisseção de $q$ resolve $V p^{K-1} = \text{custo}$, que já é a fórmula $x = \text{custo}/V$. O conteúdo independente das comparações de $x$ e da probabilidade está em `sozinha` (bisseção sobre $Z = G$ contra $\tau\max\{1, s\}$) e na álgebra de $\text{custo}/V$.

**(d) Repetições entre cenários** (linhas 75-82). Economia, barganha, limiar $a_\chi$, pico de $D$, interesse e ideal do mediano não dependem de $c$ nem de $K$. O cenário 6 repete o cenário 1 em 88 comparações; os cenários 4 e 5 repetem os cenários 1 e 2 em 68 cada. São 224 das 1261 entradas.

**(e) Zero contra zero**. Em $\chi = 4$, $a = 0{,}7$ e $a = 0{,}8$, as oito comparações de fronteira comparam 0 com 0.

**Correção para (c), (d) e (e).** Dar tipos próprios a essas entradas ou acrescentar ao relatório um parágrafo com as contagens, como a segunda rodada da revisão do script anterior pediu para o mesmo problema.

## Problemas minor

### m1. Afirmações da seção 5 da nota sem conferência (linhas 84-117, 583-588) — -1

**Erro real de cobertura.** O script compara os limiares numéricos com as fórmulas fechadas, e não com os valores escritos na seção 5 ($a_1 = 0{,}375$; $a_2 = 0{,}5$; $a_3 = 0{,}5625$; $a_\chi = a_4 = 0{,}6$). O limiar $a_m = 0{,}667$ não é calculado. A frase "os tetos de viabilidade não restringem em nenhuma linha" e o valor $Y - w_A = 0{,}068$ em $a_\chi$ não têm comparação. Correção: uma constante `LIMIARES_NOTA` conferida com `ler_nota`; uma bisseção de $L_A = 1/2$ para $a_m$; um `conferir_logico` por linha do painel com `num["r"] * f_num["unida"] < 1` e `max(1, s_num) * f_num["inf_equipes"] < 1`. Conferi à mão os quatro limiares, $a_m$ e $Y - w_A = 3/44 = 0{,}0682$: todos corretos na nota.

### m2. Em $\chi = 4$, testes perfil a perfil e equilíbrio misto sem o regime de substituição (linhas 42, 686-687) — -1

**Erro real de cobertura.** Em `A_GRID_PERFIS`, o único ponto de $\chi = 4$ acima de $a_\chi = 0{,}75$ é $a = 0{,}80$, onde a fronteira é nula e o ponto é pulado pela linha 687. O `continue` não deixa registro no relatório. Correção: acrescentar 0,90 a `A_GRID_PERFIS` (fica fora de todos os limiares $a_n$, que não passam de 0,75) e escrever no texto do cenário os pontos pulados.

### m3. Parâmetros sem validação (linhas 75-82, 594-607, 785-790) — -1

**Erro real, sem efeito nos seis cenários atuais.** Com $\chi \ge (1+\alpha)/(1-\alpha) = 7$, a bisseção de $a'$ (linha 600) falha com "bissecao sem troca de sinal". Com $K = 1$, `misto_fechado` divide por zero (linha 498). Com $\alpha \le 1/2$ o mediano nunca é do grupo $A$. Correção: no início de `rodar`, exigir $1/2 < \alpha < 1$ e, por cenário, $\chi > 1$, $c > 0$, $K \ge 2$ e $\chi < (1+\alpha)/(1-\alpha)$ quando $\chi \ge \alpha/(1-\alpha)$, como o script anterior passou a fazer.

### m4. Variável morta e `nan` no relatório (linhas 613, 639-640, 666, 804) — -1

**Erro real, cosmético.** `razoes_massa` é preenchida e nunca lida. Em $\chi = 4$, $a = 0{,}7$ e $0{,}8$, `razao_massa` é `nan` e a tabela do cenário imprime "nan". Se um `nan` chegar a `Comparacao.erro`, o `max` da linha 804 passa a depender da ordem. Correção: remover `razoes_massa`; fazer `fmt` devolver "n.d." para `nan`; na linha 804, ignorar `nan` no máximo.

### m5. `FOLGA_LIMIAR` em unidades diferentes; tolerância absoluta para fronteiras pequenas (linhas 369, 377-379, 545, 625) — -1

**Erro real de desenho, sem efeito nos pontos atuais.** `n_estrela_numerico` aplica a folga de 1e-6 a uma diferença de lucros ($\Pi - n\delta$); `n_estrela_fechado` aplica a mesma constante a $s$, que é adimensional. Como $\delta$ fica entre 0,02 e 0,5 nos pontos das grades, a folga numérica equivale a 2e-6 até 5e-5 em unidades de $s$, e há uma faixa de $s - n$ em que os dois lados discordariam. Nenhum ponto das grades cai nela: fora dos limiares, o menor $|\Pi - n\delta|$ é cerca de 0,01. Correção: no lado numérico, testar `s_num <= n + FOLGA_LIMIAR`.

`conferir` divide o erro por $\max\{1, |\text{referência}|\}$, de modo que fronteiras da ordem de 1e-3 são conferidas com 1e-6 absoluto, isto é, 0,1% a 0,2% do valor. No ponto $\chi = 1{,}8$, $K = 4$, $a = 0{,}9$, trocar $Y + cs^2$ por $cs^2$ na fronteira inferior mudaria o resultado em 2e-7 e passaria. O erro seria apanhado em outros pontos da grade. Correção: para o tipo `fronteira`, dividir por $\max\{10^{-3}, |\text{referência}|\}$; o ruído numérico relativo é da ordem de 4e-8.

## Sugestões de estilo (sem dedução)

- **Linhas longas**: 69 linhas passam de 99 colunas (por exemplo 580, 597, 643-644, 811).
- **`analisar_cenario`** tem cerca de 150 linhas e mistura cálculo, conferência e formatação. Separar em painel, perfis e misto.
- **Repetição**: o padrão `Comparacao(nome, abs(v - ref), tol, "nota", abs(v - ref) <= tol)` aparece seis vezes (linhas 651, 656, 659, 738, 774, 776). Uma função `conferir_nota(nome, valor, escrito, registro)` resolve.
- **Texto mágico**: `cen.rotulo == "painel da nota"` (linha 642) identifica o cenário a conferir com a nota. Um campo booleano em `Cenario` é mais seguro.
- **Funções internas** (`falta` duas vezes, `substituir_todos`, `folga_ao_substituir`, `fronteira`) sem docstring.
- **Relatório**: sai sem acentos, ao contrário dos demais arquivos de `quality_reports/`, e o cabeçalho não traz `ALPHA`, `MASSA_FIXA`, a grade de alíquotas nem as tolerâncias.
- **Resumo por tipo**: a coluna "Maior erro" mistura erro relativo (`conferir`), absoluto (`nota`) e 0 ou 1 (`conferir_logico`).
- **Enquadramento de $a_0$ e $a'$** (linhas 599-600): os extremos usam `lim_fec["a_chi"]`. Usar `lim_num["a_chi"]` mantém o lado numérico sem fórmula fechada.
- **Fronteira inferior pelo teste de Nash**: `e_equilibrio([0.0] * k, ...)` em $0{,}9\,\underline\tau$ (esperado falso) e $1{,}1\,\underline\tau$ (esperado verdadeiro) conferiria a fronteira inferior pela rotina geral de desvios.
- **Perfis assimétricos**: o teste perfil a perfil cobre só perfis com $j$ equipes de esforço igual, como a docstring diz. Uma amostra de perfis com esforços diferentes, testada por `e_equilibrio` contra a caracterização da seção 4.3, aumentaria o poder.
- **Massa fixa**: nenhum ponto de `A_GRID` tem $L_A < m$ (isso exige $a > 0{,}947$), de modo que o ramo `min(massa_fixa, l_a)` e a frase "volta a 1 quando sobra uma equipe" não são exercitados.

## Respostas às sete perguntas de domínio

### 1. As funções numéricas implementam as primitivas?

Sim, com as ressalvas de M2.

| Função | Implementa a primitiva? | Observação |
|---|---|---|
| `economia_numerica` | Sim | $Y$ por bisseção sobre o equilíbrio do mercado de trabalho; desacordo $\max\{0, \Sigma - (\chi-1)L_A\}$; prêmio pelo produto de Nash; $D$ como perda de fluxo com todos parados. Nenhum ramo depende de $a_\chi$. |
| `perda_de_fluxo` | Sim | $\Pi - \max\{0, \Pi - (\chi - w_A)m\}$: melhor entre substituir e parar. A distância até $\ell(n) = \min\{n\delta, \Pi\}$ é uma identidade. |
| `oposicao` | Sim | Integral exata da função em degraus, com as equipes ordenadas por esforço. |
| `esforco_minimo` | Sim | Bisseção sobre $Z = G$. `falta` é convexa e não decrescente no esforço próprio, com cruzamento único. |
| `defesa_compensa` | Sim | Compara interesse e custo por trabalhador; a massa da equipe se cancela. |
| `defesa_possivel_equipes` | Sim, como condição necessária | Igual por construção à condição do grupo unido: M2(a). |
| `e_equilibrio` | Sim | Resposta 4. |
| `misto_numerico` | Em parte | `sozinha` e os desvios saem das primitivas; a bisseção de $q$ resolve a própria fórmula: M2(c). |
| `limiares_numericos` | Sim | Bisseção sobre a indiferença do proprietário; seção áurea sobre $D(a)$. A função de $a_K$ é idêntica à de $a_\chi$, porque $\Pi - K\delta = \Sigma - (\chi-1)L_A$ para qualquer prêmio; as duas comparações se repetem. |
| `n_estrela_numerico` | Sim | Menor $n$ com $\Pi - n\delta \le$ folga. |

Verificações circulares ou vazias: `sup_equipes`; `r`; desvios do equilíbrio misto; $a_K$ contra $a_\chi$; repetições entre cenários; zero contra zero em $\chi = 4$. Ressalva de alcance, igual à da revisão do script anterior: os dois lados partem das mesmas condições de modelagem (preço-limite, base do imposto, desempate do proprietário); a comparação atesta a álgebra a partir delas.

### 2. As funções fechadas transcrevem a nota?

| Seção | Função | Situação |
|---|---|---|
| 3.1 | `economia_fechada` | $Y$, $L_A$, $\Sigma$, $w_A$, $\Pi$, $D$ nos dois regimes: corretos. $r$: calculado como $\Pi/D$, sem a fórmula da nota (M2(b)). |
| 3.1 | `limiares_fechados` | $a_\chi = (\chi-1)/\chi$ e máximo de $D$, $(\chi-1)\alpha/(2(\chi - \alpha(\chi-1)))$: corretos. |
| 3.2 | `fronteira_fechada` | $\min\{2(Y-w_A)/(Y + cm^2),\ 1/m\}$, zero se $w_A \ge Y$: correto. |
| 3.3 | `analisar_cenario`, linhas 593-606 | Corte $\alpha/(1-\alpha)$, $a_0 = (2\alpha-1)/\alpha$, $a' = (\chi-1)/(\alpha(\chi+1))$: corretos. A condição $\chi < (1+\alpha)/(1-\alpha)$ para $a'$ existir não é testada (m3). |
| 4.2 | `s_fechado`, `n_estrela_fechado`, `limiares_fechados` | $s = Ka/(2(\chi-1)(1-a) - a)$ e $s = Kr$; $n^* = \lceil s \rceil$, nenhum quando $s > K$; $a_n = 2n(\chi-1)/(K + n(2\chi-1))$: corretos. |
| 4.3 | `fronteiras_fechadas`, `ativas_em_equilibrio_fechado` | Fronteira superior igual à do grupo unido; inferior com $\max\{1, s\}$; massa fixa com $K = L_A/m$ real; no máximo $\min\{K, n^*\}$ ativas, esforço até $\min\{1, \sqrt{2V_A/c}\}$: corretos. |
| 4.4 | `misto_fechado` | $x = c\max\{1,s\}^2\tau/(2(Y-w_A) - \tau Y)$ e probabilidade $x^{K/(K-1)}$: corretos. |

Rederivei à mão cada fórmula a partir das primitivas: $r$, o máximo de $D$, $a_0$, $a'$, $s$ nos dois regimes, $a_n$, as duas fronteiras, $x$.

### 3. O conjunto de alíquotas sustentadas é um intervalo inicial?

Sim, em aritmética exata, para os três indicadores.

- `defesa_compensa` com massa $L_A$, com massa $L_A/K$ ou com massa fixa: o esforço exigido é $m\tau$, com $m$ constante em $\tau$ ($r$ ou $\max\{1,s\}$). A condição $V_A(\tau) \ge \tfrac{c}{2}m^2\tau^2$ equivale a $\tau \le 2(Y-w_A)/(Y + cm^2)$, e a viabilidade a $\tau \le 1/m$. A interseção de dois intervalos iniciais é um intervalo inicial; com $w_A \ge Y$ o conjunto é vazio.
- `defesa_possivel_equipes`: $\min\{1, \sqrt{2V_A/c}\} \ge r\tau$ equivale às duas condições acima com $m = r$.

Em ponto flutuante a propriedade falha quando $Y - w_A$ é nulo ou da ordem do ruído (C1). Fora disso há dois desvios inofensivos. Quando $\tau\Pi \le 10^{-11}$, o esforço exigido é tratado como zero e o indicador continua verdadeiro; isso só ocorre no primeiro ponto da grade de alíquotas, para $a$ pequeno em `conferir_extremos_da_nota` (em $a = 0{,}02$, $\Pi = 0{,}0076$). E a verificação de intervalo inicial é feita só nos pontos da grade.

### 4. `e_equilibrio` e o teste de desvios de `misto_numerico`

**`e_equilibrio`**: a afirmação da docstring está certa. O ganho por trabalhador da equipe é $V_A \cdot 1\{Z \ge G\} - \tfrac{c}{2}e^2$. $Z$ é contínua e não decrescente no esforço próprio, e o proprietário recua quando indiferente; o conjunto de esforços que garantem a retirada é $[e_{\min}, 1]$. Abaixo de $e_{\min}$ o ganho é $-\tfrac{c}{2}e^2$, máximo em 0; a partir de $e_{\min}$ é $V_A - \tfrac{c}{2}e^2$, máximo em $e_{\min}$. O código trata os casos de borda: outros bastam sozinhos (`minimo = 0.0`), retirada inviável (`minimo is None`), $V_A$ negativo. Conferi à mão, em $\chi = 2{,}5$, $a = 0{,}45$ e $a = 0{,}65$, que os dois lados dão os mesmos conjuntos (seção "Valores esperados").

**`misto_numerico`**: o teste está certo. As outras $K - 1$ equipes agem de modo independente com probabilidade $1 - q$, e `math.comb(k - 1, agem) * (1 - q) ** agem * q ** (k - 1 - agem)` com `agem` de 0 a $K - 1$ é a binomial correta. O perfil `[esforco] + [sozinha] * agem` omite as equipes que não agem, e `oposicao` devolve o mesmo valor com ou sem esforços nulos na lista. Desvios puros bastam, porque o ganho é linear na mistura própria. O teste tem pouco poder: M2(c).

### 5. Tolerâncias e folgas

| Constante | Falha espúria? | Aprova erro real? |
|---|---|---|
| `FOLGA_VIAVEL = 1e-11` | Sim, no empate de M1: o ruído da economia numérica (1e-9 a 1e-8) é maior que a folga. Fora de empates, não: a bisseção deixa $Z$ a menos de 1e-13 de $G$. | Não. Desloca o teto de viabilidade em $10^{-11}/\Pi$. No teste de desvios, o ganho atribuível à folga é no máximo $c\,e \cdot 10^{-11}/\ell$, abaixo de 5e-10. |
| `FOLGA_LIMIAR = 1e-6` | Não. Em $a = 0{,}5$ ($n = 2$) o ruído de $\Pi - 2\delta$ é até 2,4e-9; em $a = 0{,}6$ ($n = K$) é da ordem de 1e-16, porque $\Pi - K\delta = \Sigma - (\chi-1)L_A$ não depende do prêmio. | Não nas grades atuais: fora dos limiares, o menor $|\Pi - n\delta|$ é cerca de 0,01. Unidades inconsistentes: m5. |
| `TOL_PAYOFF = 1e-9` | Não. Os custos e interesses testados são de 1e-5 ou mais. | Não. Na fração 1,05, $V_A - \tfrac{c}{2}e^2 = -0{,}05\,\tau(Y - w_A)$, de módulo 1,8e-5 ou mais. |
| `TOL_COMPARE = 1e-6` | Não. O ruído é de 2,4e-8 em $w_A$, 4e-8 relativo nas fronteiras, cerca de 1e-8 nos limiares. | Frouxa para fronteiras da ordem de 1e-3: m5. |
| `TOL_EXATA = 1e-10` | Não; a bisseção de $Y$ erra 5e-14. | Não. |
| `ler_nota`, 0,51 unidade da última casa | Não. A margem de 0,01 unidade absorve os dois valores da nota que são metades exatas: $\Pi = 1{,}21875$ escrito 1,2188 e $D = 0{,}28125$ escrito 0,2813, em $a = 0{,}8$. | Não. Detecta qualquer arredondamento errado: é o que ocorre com o segundo pico (N1). |
| `TAU_PISO = 1e-9` | Sim: C1. | — |

**Pontos sobre limiares no painel da nota.** Em $a = 0{,}5$ e $a = 0{,}6$ a única grandeza descontínua é $n^*$, e os dois lados leem "preferir parar" em sentido fraco com folga: o numérico dá 2 e 4, a fórmula dá $\lceil 2 - 10^{-6} \rceil = 2$ e $\lceil 4 - 10^{-6} \rceil = 4$, a nota traz 2 e 4. Em $a = 0{,}6$, `economia_fechada` cai no ramo de gargalo (`0.6 <= 1.5 / 2.5` é verdadeiro em ponto flutuante), e os dois ramos coincidem ali. As fronteiras dependem de $\max\{1, s\}$ e de $r$, contínuos. O mesmo vale para $a = 0{,}6 = a_3$ no cenário com $K = 3$. Os testes perfil a perfil usam `A_GRID_PERFIS`, que conferi contra os limiares $a_n$ dos seis cenários: nenhum ponto coincide, e o mais próximo fica a 0,0045 (0,55 contra 0,5455, em $\chi = 4$, $K = 4$ e em $\chi = 2{,}5$, $K = 3$).

**Cenário $\chi = 4$, $a = 0{,}8$.** C1. Dois efeitos menores no mesmo ponto: pela conta de arredondamento à mão, `0.8 * 0.75` dá 0,6000000000000001, `fec["y"]` sai 2,5000000000000004 e `fronteira_fechada` devolve cerca de 1,7e-16 em vez de 0, o que não altera nenhuma comparação; e o ponto é pulado nos testes perfil a perfil pela linha 687 (m2).

### 6. Erros que fariam o script parar

- **`RuntimeError` em `maior_aliquota`**: C1. É o único que encontrei.
- **Bisseção sem troca de sinal**: nenhuma. Economia: $f(0) = -1$ e $f(5) \ge 0{,}25$. Limiares: negativo em 1e-6 e positivo em $1 - 10^{-6}$ para todo $n$ e todo cenário, com cruzamento único. $a_0$ e $a'$ em $\chi = 4$: $-(Y - w_A)$ vale -0,0025 em 0,01 e +0,214 em 0,75; $Y - w_A$ vale -0,214 em 0,75 e +1,49 em 0,999. `esforco_minimo`, `esforco_comum` e a bisseção de $q$ só são chamadas com os sinais garantidos pelos testes anteriores.
- **Divisão por zero**: nenhuma. $L_A > 0$ e $D > 0$ para $a$ em $[10^{-6}, 1 - 10^{-6}]$; o denominador de `s_fechado` no ramo de gargalo é pelo menos $(\chi-1)/\chi$; o de `misto_fechado` é maior que $Y - w_A > 0$ em $\tau = \underline\tau/2$; `k - 1.0` é positivo para $K \ge 2$; `razao_massa` é protegida por `TAU_MINIMO`.
- **Índice fora da faixa**: nenhum. As tabelas transcritas têm oito linhas, como `A_GRID`; os índices de extremos vêm de `range(1, len(grade) - 1)`.
- **`None` onde se espera número**: nenhum. Os chamadores tratam `None` de `esforco_minimo`, `esforco_comum`, `misto_numerico` e `n_estrela_*`.
- **Formatação de `nan`**: não levanta exceção; imprime "nan" (m4).
- **Laço de refino de `maior_aliquota`** (linhas 196-201): sem limite de iterações, e termina, porque o intervalo cai à metade a cada passo e a parada em 1e-13 fica acima do espaçamento dos números de ponto flutuante em $[0, 1]$.

### 7. Valores transcritos da nota

Todos conferem com a nota.

- `TABELA_NOTA`: as 80 entradas conferem com a tabela da seção 5. A coluna $r$ das quatro primeiras linhas está na nota como "1" e no script como "1,000", o que só aperta a tolerância.
- `TAXA_NOTA`: as 24 entradas conferem.
- `RAZAO_MASSA_NOTA`: os oito valores conferem com a seção 4.3; o primeiro está na nota como "1" e no script como "1,00".
- `MISTO_NOTA`: $a = 0{,}3$, $\tau = 0{,}05$, $x = 0{,}571$, probabilidade 0,47. Confere.
- `EXTREMOS_NOTA`: pico em $4/9$ (0,080), vale em $a_\chi$ (0,048), segundo pico perto de 0,69 (0,1085). Confere. As tolerâncias de posição (2e-3, 2e-3, 5e-3) são do script.

Refiz à mão cada valor a partir das fórmulas da nota. As 80 entradas da tabela, as 24 de alíquota, as oito razões e os dois números do equilíbrio misto estão dentro de 0,5 unidade da última casa. A exceção é o valor do segundo pico (N1). Ficaram de fora da transcrição os itens de m1.

## Pontos positivos

- A economia, a barganha, a perda de fluxo e a oposição saem das primitivas, sem ramo por regime no lado numérico.
- `e_equilibrio` é um teste de Nash geral, com a redução dos desvios a dois candidatos justificada e correta.
- As falhas são acumuladas e o relatório é gravado antes da saída com código 1.
- `conferir` reprova `nan` (`erro <= tol` é falso).
- `A_GRID_PERFIS` fica fora dos limiares $a_n$ dos seis cenários; conferido ponto a ponto.
- `FOLGA_LIMIAR` resolve os dois pontos do painel que caem sobre limiares, como a nota pede.
- A margem de 0,51 em `ler_nota` foi bem escolhida: absorve as duas metades exatas da tabela.
- O cenário com $c = 0{,}01$ ativa o teto de viabilidade em vários pontos (grupo unido em $a = 0{,}8$ e $0{,}9$; fronteira inferior a partir de $a = 0{,}65$).
- Caminhos relativos a `__file__`, só biblioteca padrão, sem aleatoriedade, comando de execução documentado.
- Anotações de tipo em todas as funções; docstrings em todas as de módulo.

## Valores esperados na primeira execução (contas à mão)

Servem para conferir a execução depois das correções. Valem para a estrutura atual de cenários e grades.

**Contagem**: 1261 comparações. Por tipo: economia 144; barganha 240; fronteira 192; n* 48; aliquota 48; limiar 39; interesse 8; nota 122; perfil 280; misto 140. Por cenário: 304, 192, 182, 191, 190, 192; mais 10 dos itens fora das tabelas. As correções mudam esses números.

**Falha legítima esperada**: "nota: segundo pico, valor", com erro de cerca de 5,3e-5 contra tolerância de 5,1e-5 (N1). A posição passa: 0,6927 contra 0,69, tolerância 5e-3.

**Limiares**:

| Cenário | $a_\chi$ | $a_1$ | $a_2$ | $a_3$ | $a_4$ | Máximo de $D$ |
|---|---|---|---|---|---|---|
| $\chi = 2{,}5$, $K = 4$ | 0,6000 | 0,3750 | 0,5000 | 0,5625 | 0,6000 | 0,4091 |
| $\chi = 1{,}8$, $K = 4$ | 0,4444 | 0,2424 | 0,3478 | 0,4068 | 0,4444 | 0,2500 |
| $\chi = 4$, $K = 4$ | 0,7500 | 0,5455 | 0,6667 | 0,7200 | 0,7500 | 0,6429 |
| $\chi = 2{,}5$, $K = 3$ | 0,6000 | 0,4286 | 0,5455 | 0,6000 | | 0,4091 |
| $\chi = 1{,}8$, $K = 2$ | 0,4444 | 0,3478 | 0,4444 | | | 0,2500 |

Em $\chi = 4$: $a_0 = 0{,}6667$ e $a' = 0{,}8000$.

**Painel da nota**: as duas tabelas do relatório devem repetir as da seção 5 em todas as casas.

**Extremos de $\bar\tau$ no painel da nota**: máximos locais da grade de passo 0,02 em 0,44 e 0,70; mínimo em 0,60. Refinados: primeiro pico em 0,4444 com valor 0,0800; vale em 0,6000 com 0,0484; segundo pico em 0,6927 com 0,10855.

**Perfis de defesa, painel da nota** (números de equipes ativas em equilíbrio, com as frações atuais):

| $a$ | $0{,}25\,\bar\tau$ | $0{,}5\,\bar\tau$ | $0{,}9\,\bar\tau$ | $1{,}05\,\bar\tau$ |
|---|---|---|---|---|
| 0,45 ($s = 1{,}5$; $n^* = 2$) | 1, 2 | 1, 2 | 2 | nenhum |
| 0,65 ($s = 5{,}90$; sem $n^*$) | 2, 3, 4 | 3, 4 | 4 | nenhum |

**Equilíbrio misto em $\tau = \underline\tau/2$, painel da nota**:

| $a$ | $\tau$ | $x$ | Probabilidade de implementação |
|---|---|---|---|
| 0,30 | 0,03320 | 0,3039 | 0,2043 |
| 0,45 | 0,02669 | 0,3744 | 0,2699 |
| 0,55 | 0,00982 | 0,4494 | 0,3443 |
| 0,58 | 0,00592 | 0,4647 | 0,3599 |
| 0,65 | 0,00547 | 0,4864 | 0,3825 |
| 0,80 | 0,00248 | 0,4979 | 0,3947 |

Nesses pontos $\underline\tau$ é o termo de dissuasão, e $x = c\,m^2/(Y + 2c\,m^2)$ com $m = \max\{1, s\}$.

## Observações sobre a nota (fora da nota do script)

- **N1. Segundo pico de $\bar\tau$.** A seção 5 diz "segundo pico perto de $a = 0{,}69$ (0,1085)". No regime de substituição, com $c = 1$, $\bar\tau(a) = (2 - 3{,}5\,(1 - 0{,}75a))/(1 + (1 - 0{,}75a)\,r^2)$ e $r = (7a - 3)/(3(1-a))$. Contas à mão: $\bar\tau(0{,}69) = 0{,}108516$; $\bar\tau(0{,}692) = 0{,}108551$; $\bar\tau(0{,}693) = 0{,}108553$; $\bar\tau(0{,}694) = 0{,}108544$. O máximo fica em $a \approx 0{,}6927$ e vale cerca de 0,10855, que arredonda para 0,1086. O número da nota é o valor em $a = 0{,}69$. O script transcreve a nota fielmente e vai acusar a diferença. Duas saídas para quem escreve a nota: corrigir para "segundo pico em $a \approx 0{,}693$ (0,1086)", ou manter 0,1085 dizendo que é o valor em $a = 0{,}69$ e, nesse caso, o script deve avaliar a fronteira em 0,69 em vez de no máximo.
- **N2. Fronteira inferior na igualdade.** A seção 4.3 diz que todo equilíbrio em estratégias puras é de defesa se e só se $\tau \le \underline\tau$. Em $\tau = \underline\tau$ a equipe que dissuadiria sozinha está indiferente, e o perfil sem esforço é equilíbrio de Nash. A equivalência vale com desigualdade estrita, ou com a convenção de que a equipe indiferente age. O script segue a redação da nota (`>=` na linha 310), e a diferença não afeta nenhum número.
- **N3. Tetos de viabilidade.** A frase "os tetos de viabilidade não restringem em nenhuma linha" está correta para as oito linhas, pelas contas à mão.

## O que não pude verificar

- **Execução.** O script não foi rodado. Não há confirmação em tempo de execução de que ele termina, de quanto demora, nem de quais comparações passam. A previsão de C1 vem de uma conta de arredondamento com hipótese de erros uniformes e independentes; a de M1 identifica o empate e deixa o sinal do desfecho em aberto.
- **Sintaxe.** Conferida com um comando `python3 -I -c` que lê o arquivo como texto, chama `ast.parse` sobre ele, conta os nós `FunctionDef` e lista as linhas com mais de 99 colunas. O comando analisa o texto sem executá-lo. Resultado: sem erro de sintaxe, 43 funções, 69 linhas longas. Nomes indefinidos e erros de tipo foram procurados só por leitura.
- **Rotinas `bissecao` e `secao_aurea_max`.** Não as testei em isolamento, por instrução. São cópias das rotinas do script anterior (só muda o nome de uma variável local), testadas em isolamento na revisão de 12/12, de onde vêm os números de erro usados aqui (8e-9 da largura na seção áurea, 1e-13 na bisseção).
- **Valores esperados.** Contas à mão, com quatro a seis casas.
- **Tempo de execução.** Estimo de 15 a 40 segundos (cerca de 8 milhões de avaliações de `oposicao`); a primeira opção de correção de M2(a) acrescenta de 5 a 20 milhões, conforme a grade.
- **Modelagem da nota.** Conferi o script contra a nota. As escolhas de desenho da seção 9 e as objeções da seção 8 da nota ficam fora desta revisão.

## Segunda rodada

**Data**: 2026-12-14
**Método**: leitura estática integral da versão reescrita (as 1019 linhas, sem me apoiar na lista de mudanças informada), com a skill `review-python`, anterior à primeira execução. O script não foi executado, nem trechos dele, e nenhum arquivo do projeto foi editado além deste parecer. As contas foram feitas à mão. As conferências por máquina leram o arquivo como texto, sem executá-lo; estão descritas na seção "O que não pude verificar nesta rodada".
**Versão revisada**: SHA-256 `6cafdaf8c36f348b316fe44867dd847329130c77d8030530251be5b346d61ad3` (1019 linhas).
**Nota conferida**: SHA-256 `871ade13911f356b29d9afa2a2a042bedef2970b50870c19ab8946c3c5fb5c64`. Mudaram, em relação à primeira rodada, a fronteira inferior da seção 4.3 (linhas 91 e 93), o segundo pico da seção 5 (linha 127) e duas linhas da tabela de comparação da seção 8. As duas tabelas da seção 5 estão iguais.
**Arquivo de resultados**: `quality_reports/2026-12-14_substituicao-divisao-resultados.md` não existe; o script continua sem ter sido rodado.

### Resumo

Os doze achados da primeira rodada (C1, M1, as cinco partes de M2, m1 a m5) foram tratados. Dez estão resolvidos; M2(d) e m3 estão resolvidos no essencial e deixam um resíduo cada (n4 e n3, abaixo). A reescrita não introduziu bug de domínio, exceção nem falha espúria que eu tenha encontrado. As respostas às três perguntas desta rodada são: sim, nenhuma, sim. `TOL_PAYOFF = 1e-11` não gera reprovação espúria nos pontos testados (o ganho numérico de desvio chega a 1,3e-13). A conta do comentário de `TOL_FRONTEIRA_REL` está certa como limite superior e imprecisa na redação (n2).

Restam quatro problemas menores. Três são de registro (o que o relatório e um comentário afirmam) e um é de robustez a mudança de parâmetros. Nenhum altera o resultado de qualquer comparação com os parâmetros atuais.

### Nota geral: A (96/100)

**LIBERADO PARA RODAR.**

| # | Severidade | Problema | Dedução |
|---|---|---|---|
| n1 | Minor | O relatório descreve como relativo um erro que o código calcula em termos absolutos: $x$ e probabilidade do equilíbrio misto, e a coluna "Maior erro" (linhas 593-597, 815-817, 944-946, 967-968) | -1 |
| n2 | Minor | Comentário de `TOL_FRONTEIRA_REL`: o limite de 1,1e-6 combina grandezas de pontos diferentes e não vale para $x$ do equilíbrio misto, que herda até o dobro (linhas 57-59) | -1 |
| n3 | Minor | `protegido` só captura `RuntimeError` e `ValueError`; `validar_parametros` não confere a estrutura de que as tabelas transcritas dependem, e um `KeyError` encerraria a execução sem relatório (linhas 915-921, 902-912, 664-665, 732) | -1 |
| n4 | Minor | $s$ e $n^*$ são conferidos nos seis cenários; o texto "Alcance das comparações" diz que a barganha é conferida uma vez por $\chi$, e 16 entradas do cenário 6 repetem as do cenário 1 (linhas 713-716, 955-957) | -1 |
| | | **Total** | **-4** |

Itens listados na rubrica de scripts Python: nenhuma dedução. `ast.parse` aceita o arquivo; só há imports da biblioteca padrão, em ordem e todos usados; não há caminho absoluto; não há aleatoriedade; as 51 funções (incluídas as internas) têm anotação de retorno e docstring; o relatório sai em tabelas Markdown; nenhum bug de domínio encontrado.

**Escolha que fica com quem coordena**, com os lados de cada opção:

- **Rodar a versão atual.** Ganha: resultado imediato, com a versão exatamente como revisada (hash acima). Perde: o arquivo de resultados sai com três frases imprecisas no cabeçalho (n1 e n4). Nenhum número muda. Corrigir depois exige rodar de novo, cerca de um minuto, para regravar o cabeçalho.
- **Corrigir antes só os textos e rodar.** São três literais do cabeçalho e um comentário (linhas 944-946, 955-957, 967-968 e 57-59; redações sugeridas em n1, n2 e n4). Nenhuma conta muda. Ganha: um único arquivo de resultados, com cabeçalho exato. Perde: a versão executada deixa de ser a do hash revisado, e quem coordena precisa confirmar que só essas linhas mudaram.
- **Corrigir os quatro, com mudança de código em n1 e n3, e pedir terceira rodada.** Ganha robustez a mudanças futuras de parâmetros. Perde mais um ciclo, por problemas que não se manifestam com os parâmetros atuais.

Recomendo a segunda. A primeira é aceitável pela rubrica (nota acima de 90).

### Situação de cada achado da primeira rodada

| Achado | Situação | Evidência no arquivo |
|---|---|---|
| C1. Exceção em $\chi = 4$, $a = 0{,}8$ | **Resolvido** | `interesse` sem cancelamento (linhas 291-297): o sinal de $V_A$ segue o de $Y - w_A$ numérico em qualquer $\tau$. `protegido` (linhas 915-921) envolve cada cenário e os dois itens fora das tabelas (linhas 998-1001, 1004, 1006); a gravação (linhas 1010-1011) é alcançada depois de `RuntimeError` ou `ValueError`. Resíduo: n3. |
| M1. Frações sobre o teto | **Resolvido** | `FRACOES_TAU = (0.20, 0.45, 0.90, 1.05)` (linha 46). Com a fronteira no teto, $e_j = fK/j$ vale 0,2 a 4,2 e nunca 1 para $K \in \{2, 3, 4\}$; o valor mais próximo de 1 é 0,9. O comentário das linhas 43-45 está correto. |
| M2(a). Fronteira superior com equipes | **Resolvido** | `existe_defesa_equipes` (linhas 465-473) varrida por `maior_aliquota` com 60 pontos (linha 500). A condição necessária ficou na chave `sup_necessaria` (linha 499), com tipo próprio (linha 710). |
| M2(b). Fórmula de $r$ | **Resolvido** | `r = 1.0` no gargalo (linha 254) e $2a/((\chi-1)(1-a)) - 1$ na substituição (linha 259), como na seção 3.1. |
| M2(c). Desvios do equilíbrio misto | **Resolvido por declaração** | Tipo "misto: desvios" (linhas 818-819) e item no "Alcance das comparações" (linhas 963-964). |
| M2(d). Repetições entre cenários | **Parcial** | Economia, barganha, limiares que só dependem de $\chi$, interesse e ideal do mediano entram uma vez por $\chi$ (linhas 656-659, 672, 680, 701-705, 720-723); $a_n$ uma vez por par ($\chi$, $K$); $a_K$ saiu (linhas 556-557, 570, 582). Restam $s$ e $n^*$: n4. |
| M2(e). Zero contra zero | **Resolvido** | Tipo "fronteira nula" (linhas 606-609), dez entradas em $\chi = 4$, $a = 0{,}7$ e $0{,}8$. |
| m1. Seção 5 sem conferência | **Resolvido** | `LIMIARES_NOTA` e `FOLGA_EM_A_CHI_NOTA` (linhas 122-124, 663-667); $a_m$ por bisseção de $L_A = 1/2$ (linhas 572, 584); tetos de viabilidade (linhas 742-746). |
| m2. $\chi = 4$ sem regime de substituição nos perfis | **Resolvido** | 0,90 em `A_GRID_PERFIS` (linha 42); pontos pulados registrados (linhas 778-780, 825-827). |
| m3. Parâmetros sem validação | **Resolvido, com resíduo** | `validar_parametros` (linhas 902-912), chamada na linha 988. Resíduo: n3. |
| m4. Variável morta e `nan` | **Resolvido** | `razoes_massa` saiu; `fmt` devolve "n.d." (linhas 635-636); o máximo ignora `nan` (linhas 930-932). |
| m5. Unidades de `FOLGA_LIMIAR`; tolerância das fronteiras | **Resolvido** | `n_estrela_numerico` testa $\Pi/\delta \le n + $ folga (linhas 382-385); `conferir_fronteira` usa erro relativo ao valor fechado (linhas 600-611). |
| N1 e N2 (nota do modelo) | **Corrigidos na nota** | Linha 127: "segundo pico em $a \approx 0{,}693$ (0,1086)"; linha 91: desigualdade estrita. `EXTREMOS_NOTA` acompanha (linha 129). Ver N4 abaixo. |

Sugestões de estilo da primeira rodada adotadas: `conferir_nota` (linhas 619-628); campo `confere_nota` (linha 81); cabeçalho com parâmetros e tolerâncias (linhas 941-946); enquadramento de $a_0$ e $a'$ com `lim_num["a_chi"]` (linhas 678-679); teste de Nash do perfil sem esforço (linhas 798-806); `analisar_cenario` dividida (linhas 650, 693, 767, 837); docstrings nas funções internas. Não adotadas: linhas longas (68 passam de 99 colunas), amostra de perfis assimétricos, ponto com $L_A < m$ na massa fixa.

### Respostas às três perguntas desta rodada

#### 1. O conjunto verdadeiro de `existe_defesa_equipes` é intervalo inicial na grade de 60 pontos?

Sim, nos 48 pares (cenário, $a$), pela análise à mão. A grade vai de 1e-9 a 1 com razão $10^{9/59} = 1{,}42$ entre pontos.

**Abaixo da fronteira, o perfil com $j^* = \min\{K, n^*\}$ equipes ativas é aprovado em todos os pontos da grade.** Passo a passo:

- `esforco_comum` devolve $e = \tau r$ com erro de até 2,8e-14 (a bisseção em $[0, 1]$ para depois de 44 divisões, com largura 5,7e-14). $Z$ fica a menos de 6e-14 do ganho, e `retirada` é verdadeira pela folga de 1e-11.
- Cada equipe ativa é pivotal já no primeiro ponto da grade. Sem ela faltam $\tau\,\Pi\rho$ de oposição, com $\rho = [\ell(j^*) - \ell(j^*-1)]/\ell(j^*)$. O menor $\Pi\rho$ nos 48 pontos é 0,0268 ($\chi = 2{,}5$, $K = 4$, $a = 0{,}40$, onde $s = 1{,}143$), o que dá 2,7e-11 em $\tau = 10^{-9}$, acima de `FOLGA_VIAVEL`. Nos demais pontos $\Pi\rho \ge 0{,}046$.
- O melhor desvio da equipe pivotal é o esforço mínimo recalculado, que difere de $e$ só pelo erro de bisseção (conta na seção seguinte). `melhor > atual + TOL_PAYOFF` é falso.
- Para as equipes inativas, `oposicao([0.0, *outros])` recebe o mesmo multiconjunto de esforços do perfil e devolve o mesmo número; `melhor` e `atual` são iguais.
- Se a pivotalidade falhasse pela folga em algum ponto baixo da grade, o perfil ainda seria aprovado enquanto $\tfrac{c}{2}e^2 \le 10^{-11}$. Uma faixa de reprovação exigiria $\Pi\rho < 2{,}2 \cdot 10^{-6}\sqrt{c}\,r$, o que só ocorre sobre um limiar exato.

**Acima da fronteira nenhum perfil é aprovado.** Quando o termo de dissuasão é o que vale, $V_A - \tfrac{c}{2}e^2 = -\tau (Y - w_A)(\tau/\bar\tau - 1)$ e a reprovação começa em $\bar\tau + 10^{-11}/(Y - w_A)$, deslocamento de no máximo 4,4e-10 (2,9e-8 em termos relativos, em $\chi = 4$, $a = 0{,}65$). Quando o teto é o que vale (cenário com $c = 0{,}01$, $a = 0{,}8$ e $0{,}9$), `esforco_comum` devolve `None` a partir de $1/r + 10^{-11}/\Pi$. Perfis com menos equipes exigem mais esforço e caem antes. Com $V_A \le 0$ a guarda da linha 471 devolve falso.

**Pontos especiais.**

- $a = 0{,}5 = a_2$ ($\chi = 2{,}5$, $K = 4$; cenários 1 e 6). $\Pi - 2\delta$ numérico vale $-\eta/2$, com $\eta$ o erro do prêmio na seção áurea: módulo de até 2,4e-9 e sinal desconhecido. Nos dois sinais o perfil com duas equipes tem $\rho \approx 1/2$ e é aprovado até $\bar\tau(1 - 6 \cdot 10^{-9})$ ou mais. O perfil com três equipes é aprovado ou reprovado conforme o ruído, sem efeito sobre a união.
- $a = 0{,}6 = a_\chi$ ($K = 4$ e $K = 3$). $\Pi - K\delta = \Sigma - (\chi-1)L_A$ não depende do prêmio e vale zero a menos de 1e-16; $\rho = 1/K$.
- $\chi = 4$, $a = 0{,}7$. $Y - w_A = -0{,}061$; o indicador é falso em toda a grade, a fronteira sai 0 e a comparação "fronteira nula" tem erro 0.
- $\chi = 4$, $a = 0{,}8$. $Y - w_A$ numérico tem módulo de até 2,4e-8 e sinal desconhecido. Se for negativo ou nulo, tudo falso e fronteira 0. Se for positivo, igual a $\Delta$, o indicador é verdadeiro exatamente onde `interesse > 0`, isto é, para $\tau < 0{,}8\,\Delta \le 1{,}9 \cdot 10^{-8}$: ali os ganhos são menores que 1e-15 e `TOL_PAYOFF` aprova todo perfil viável. O conjunto é intervalo inicial (vazio se $\Delta < 1{,}25 \cdot 10^{-9}$), e o valor devolvido, de até 1,9e-8, passa pela tolerância absoluta de 1e-6. Ver O1.

Os outros quatro indicadores (`defesa_compensa` com três massas e `defesa_possivel_equipes`) também dão intervalo inicial na grade de 400 pontos, inclusive em $\chi = 4$, $a = 0{,}8$: com a forma nova de `interesse`, a razão entre interesse e custo cai pelo menos 5% a cada passo da grade (razão 1,053), e o ruído que a bisseção do esforço põe no custo é de 6e-5, em termos relativos, no pior ponto ($\tau = 10^{-9}$).

#### 2. Nova exceção, falha espúria ou aprovação de erro real?

Nenhuma encontrada.

**Exceções.** As bisseções novas têm troca de sinal garantida: $a_m$ (linha 572) vale $-0{,}25$ em 1e-6 e $+0{,}5$ em $1 - 10^{-6}$, com $L_A$ decrescente em $a$; $a_0$ e $a'$ com `lim_num["a_chi"]` (linhas 678-679) mantêm os sinais conferidos na primeira rodada. Não há divisão por zero: `conferir_fronteira` só divide por `fechado` acima de 1e-6; `razao_massa` é protegida. As chaves de `LIMIARES_NOTA` existem em `lim_num` para $K = 4$. Tabelas com o mesmo número de colunas no cabeçalho e nas linhas (13, 5, 4, 5). `conferir_nota` com `nan` registra falha sem exceção.

**Falhas espúrias.** Conferi quatro fontes possíveis.

- Empates de teto com as frações novas: resolvidos (M1).
- Empates de custo. O perfil com $j$ ativas é equilíbrio até $f = R_j = (Y + c\,r^2)/(Y + c\,m_j^2)$, com $m_j = \max\{s/j, 1\}$. Calculei $R_j$ nos 41 pontos testados, para todo $j$. Os mais próximos de uma fração testada: 0,9042 contra 0,90 (cenário 1, $a = 0{,}58$, $j = 3$); 0,4525 contra 0,45 (cenário 4, $a = 0{,}80$, $j = 2$); 0,4460 contra 0,45 (cenário 4, $a = 0{,}90$, $j = 2$); 0,4425 contra 0,45 (cenário 2, $a = 0{,}45$, $j = 2$); 0,2066 e 0,2064 contra 0,20 (cenários 1 e 4, $a = 0{,}58$, $j = 1$). A margem mínima é 0,5% em $\tau$, o que corresponde a 1,9e-5 em ganho, contra ruído relativo da ordem de 1e-6.
- Tolerância relativa das fronteiras: o maior erro relativo previsto é 7e-7 ($\chi = 4$, $a = 0{,}65$), contra 1e-5.
- Números novos da nota: limiares com erro da ordem de 1e-8 contra 5,1e-5; $a_m$ com 3,3e-4 contra 5,1e-4; $Y - w_A$ em $a_\chi$ com 1,8e-4 contra 5,1e-4; tetos com $r\,\bar\tau \le 0{,}31$ e $\max\{1,s\}\,\underline\tau \le 0{,}09$ contra 1; segundo pico com posição a 3e-4 de 0,693 (tolerância 2e-3) e valor 0,108553, a 4,7e-5 de 0,1086 (tolerância 5,1e-5).

**Aprovação de erro real.** Nenhuma via nova. `conferir_fronteira` reprova fronteira numérica nula contra fórmula positiva (erro relativo 1) e fronteira numérica positiva contra fórmula nula (erro absoluto acima de 1e-6). A tolerância relativa de 1e-5 fecha o exemplo que dei em m5: trocar $Y + cs^2$ por $cs^2$ em $\chi = 1{,}8$, $K = 4$, $a = 0{,}9$ muda a fronteira inferior em 4,2e-4 relativo e agora falha. No cenário com $c = 0{,}01$, nos pontos em que o termo de dissuasão vale, a fronteira do teste de Nash fica de 0,5% a 2% abaixo do limite de interesse $2(Y - w_A)/Y$, de modo que a tolerância distingue as duas. Três limites de alcance continuam, todos declarados no relatório ou apontados abaixo: só perfis com $j$ equipes de esforço igual; a verificação de intervalo inicial com 60 pontos é mais fraca que com 400 (O2); $x$ do equilíbrio misto é comparado em termos absolutos (n1).

#### 3. O perfil sem esforço é equilíbrio em $1{,}1\,\underline\tau$ nos pontos de `A_GRID_PERFIS` dos seis cenários?

Sim, nos 41 pontos testados (sete por cenário; em $\chi = 4$ o ponto $a = 0{,}80$ é pulado, com registro). O teste complementar em $0{,}9\,\underline\tau$ dá "não é equilíbrio" nos mesmos 41 pontos.

No perfil sem esforço, `retirada` é falsa ($\tau\Pi$ é muito maior que a folga) e o único desvio candidato é dissuadir sozinha, com esforço $\tau\max\{1, s\}$.

- **Termo de dissuasão vale** (38 pontos). Em $1{,}1\,\underline\tau$: $V_A - \tfrac{c}{2}e^2 = -0{,}1\,\tau\,(Y - w_A)$, de módulo 2,2e-5 ou mais; o desvio não é lucrativo e o teste dá verdadeiro. Em $0{,}9\,\underline\tau$: o esforço é viável ($e \le 0{,}9$) e o ganho é $+0{,}1\,\tau\,(Y - w_A)$, no mínimo 1,8e-5 ($\chi = 4$, $a = 0{,}65$), muito acima de `TOL_PAYOFF`.
- **Teto vale** (cenário com $c = 0{,}01$, em $a = 0{,}65$, $0{,}80$ e $0{,}90$). Em $1{,}1\,\underline\tau = 1{,}1/s$ o esforço exigido é 1,1: `falta(1.0)` vale $-0{,}1\,\delta$, `esforco_minimo` devolve `None`, e o perfil sem esforço é equilíbrio. Em $0{,}9/s$ o esforço é 0,9 e o ganho de dissuadir é 0,0040, 0,0315 e 0,0225 nos três pontos.
- **Interesse negativo em $1{,}1\,\underline\tau$.** É um subcaso do primeiro item: no cenário com $c = 0{,}01$, nos quatro pontos de gargalo ($a = 0{,}30$ a $0{,}58$), $1{,}1\,\underline\tau$ passa de $2(Y - w_A)/Y$ (em $a = 0{,}30$, 0,1286 contra 0,1178) e $V_A$ é negativo. `melhor` fica em 0 e o teste dá verdadeiro.

A alíquota vem da fórmula fechada e o teste usa a economia numérica; a margem de 10% dos dois lados é ordens de grandeza maior que o ruído.

### Conferências pedidas

**`TOL_PAYOFF = 1e-11` e a bisseção a 1e-13.** Não há reprovação espúria nos pontos testados. O esforço comum sai da bisseção com erro $\xi$, $|\xi| \le 2{,}8 \cdot 10^{-14}$. O esforço mínimo recalculado para uma equipe pivotal vale $e - \xi/\rho$ quando $\xi \ge 0$ e $e + |\xi|\,\ell(j)/\ell(1)$ quando $\xi < 0$, mais um segundo erro de bisseção do mesmo tamanho. O ganho numérico de desvio é no máximo $c\,e \cdot 2{,}8 \cdot 10^{-14}\,(1 + 1/\rho)$. Nos pontos testados os piores casos são 1,3e-13 (cenário 4, $a = 0{,}55$, $j = 3$, $\rho = 0{,}030$) e 9e-14 (cenário 3, $a = 0{,}55$, $j = 2$, $\rho = 0{,}023$), 77 vezes abaixo da tolerância. Uma reprovação espúria exigiria $\rho < c\,e/350$. Como $c\,e \le \sqrt{2 V_A c} \le 1{,}5$ nos seis cenários, isso pede $s$ menos de 0,5% acima de um inteiro, isto é, um ponto colado a um limiar $a_n$. Fora dos pontos de `A_GRID` que caem sobre limiares ($a = 0{,}5$ e $a = 0{,}6$ em $\chi = 2{,}5$, tratados na resposta 1), o $s$ mais próximo de um inteiro por cima nas grades é 1,023. No teste de desvios do equilíbrio misto o ganho numérico em $e = 0$ é de até 2,6e-14.

**Comentário de `TOL_FRONTEIRA_REL`.** A divisão está certa: $2{,}4 \cdot 10^{-8}/0{,}0226 = 1{,}06 \cdot 10^{-6}$. O menor $Y - w_A$ positivo das grades é de fato 0,0226 ($\chi = 4$, $a = 0{,}65$). O número é um limite superior que não é atingido, e não cobre $x$: n2. A tolerância de 1e-5 tem folga de 9 vezes nas fronteiras e de 5 vezes em $x$.

### Problemas novos

#### n1. O relatório chama de relativo um erro calculado em termos absolutos (linhas 593-597, 815-817, 944-946, 967-968) — Minor, -1

**Erro real de registro.** `conferir` divide o erro por $\max\{1, |\text{referência}|\}$. As comparações de $x$ e da probabilidade do equilíbrio misto passam por `conferir` com `TOL_FRONTEIRA_REL` (linhas 815-817); como $x$ fica entre 0,008 e 0,5, o erro é absoluto. O cabeçalho diz "1e-05 relativo (fronteiras e equilíbrio misto)" (linhas 944-946) e "A coluna 'Maior erro' do resumo é relativa nos tipos de fórmula" (linhas 967-968); isso só vale para o tipo "fronteira". No ponto de menor $x$ (cenário 6, $a = 0{,}30$, $x = 0{,}0076$), 1e-5 absoluto equivale a 1,3e-3 relativo. Um erro de fórmula em $x$ ainda seria apanhado, porque mudaria o valor em fração da ordem de 1.

Duas correções possíveis:

- **Só o texto.** Linhas 944-946: "1e-05 relativo ao valor fechado (fronteiras); 1e-05 sobre max(1, |referência|) ($x$ e probabilidade do equilíbrio misto)". Linhas 967-968: "A coluna 'Maior erro' é relativa ao valor fechado no tipo 'fronteira'; nos demais tipos de fórmula é dividida por max(1, |referência|), absoluta para referências menores que 1; é absoluta nos tipos 'nota' e 'fronteira nula' e vale 0 ou 1 nas checagens lógicas." Não muda nenhuma conta.
- **O código.** Comparar $x$ e a probabilidade com erro relativo ao valor fechado. O erro relativo previsto é de até 2,1e-6 e passa em 1e-5. Aperta a conferência; muda uma via de cálculo depois da revisão.

Recomendo a primeira agora; a segunda quando o script for editado por outro motivo.

#### n2. Comentário de `TOL_FRONTEIRA_REL` (linhas 57-59) — Minor, -1

**Erro real em comentário; a tolerância está adequada.** O comentário diz que o erro relativo herdado de $w_A$ "chega a 2,4e-8 / 0,0226 = 1,1e-6". Os dois números vêm de pontos diferentes: 2,4e-8 é o limite do erro de $w_A$ no regime de substituição com $\chi = 4$, e 0,0226 é $Y - w_A$ em $\chi = 4$, $a = 0{,}65$, que está no regime de gargalo, onde o limite do erro de $w_A$ é $8 \cdot 10^{-9}\,a/(1-a) = 1{,}5 \cdot 10^{-8}$. Nesse ponto o erro relativo herdado é de até 6,6e-7. Além disso, $x$ depende de $2(Y - w_A) - \tau Y$, que em $\tau = \underline\tau/2$ vale entre uma e duas vezes $Y - w_A$ com erro $2\,\delta w_A$: o erro relativo de $x$ é de até o dobro do das fronteiras.

Correção: "Fronteiras e equilíbrio misto dependem de Y - w_A, cujo menor valor positivo nas grades é 0,0226 (chi = 4, a = 0,65). O erro de w_A é no máximo 2,4e-8 (1,5e-8 naquele ponto): o erro relativo herdado é no máximo 1,1e-6 nas fronteiras e o dobro em x."

#### n3. `protegido` e `validar_parametros` deixam um caminho para execução sem relatório (linhas 915-921, 902-912, 664-665, 732) — Minor, -1

**Erro real de robustez, sem efeito com os parâmetros atuais.** `protegido` captura `RuntimeError` e `ValueError`. `LIMIARES_NOTA` tem a chave `a_3`, que só existe em `lim_num` com $K \ge 4$ (linha 665), e `TABELA_NOTA[a]` exige que `A_GRID` tenha as oito chaves transcritas (linha 732). Trocar o $K$ do cenário marcado com `confere_nota`, ou um ponto de `A_GRID`, produz `KeyError`, que passa por `protegido` e encerra a execução antes da gravação: a consequência de C1 por outra via. `validar_parametros` também aceita $\chi = \alpha/(1-\alpha)$ exato, em que o enquadramento de $a_0$ e de $a'$ degenera ($a_0 = a_\chi$); esse caso pode levantar `ValueError`, que é capturado.

Correção em duas partes. Em `validar_parametros`: exigir que o cenário com `confere_nota` tenha $(\chi, c, K) = (2{,}5;\ 1;\ 4)$, os parâmetros a que os números transcritos se referem, e que `set(A_GRID) == set(TABELA_NOTA)`. Em `protegido`, há duas opções. Capturar `(ArithmeticError, LookupError, RuntimeError, ValueError)` cobre divisão por zero e chave ausente e deixa erros de programação (`TypeError`, `NameError`) aparecerem com o rastro completo. Capturar `Exception` garante o relatório em qualquer caso e esconde o rastro desses erros atrás de uma linha de falha. Recomendo a primeira.

#### n4. $s$ e $n^*$ conferidos nos seis cenários; o "Alcance" diz outra coisa (linhas 713-716, 955-957) — Minor, -1

**Erro real de registro; resíduo de M2(d).** As linhas 713-716 registram $n^*$ (tipo "n*") e $s$ (tipo "barganha") em todo cenário. O texto das linhas 955-957 diz que a barganha é conferida uma vez por valor de $\chi$. Das 144 entradas do tipo "barganha", 48 são de $s$, uma por ponto e por cenário. No cenário 6, que tem os mesmos $\chi$ e $K$ do cenário 1, as 8 de $s$ e as 8 de $n^*$ repetem as do painel da nota.

Correção, uma das duas: passar `chi_k_novo` a `analisar_painel` e condicionar a ele os dois registros (o cálculo de `n_num` e `s_num` continua, porque a tabela e a conferência com a nota os usam); ou só ajustar o texto: "Economia, barganha ($w_A$, $\Pi$, $D$, $r$), $a_\chi$, $a_m$, máximo de $D$, interesse e ideal do mediano: uma vez por valor de $\chi$. Limiares $a_n$: uma vez por par ($\chi$, $K$). $s$ e $n^*$ dependem de $K$ e entram em todos os cenários; no cenário com $c = 0{,}01$ repetem os do painel da nota (16 entradas)."

### Observações sem dedução

- **O1. $\chi = 4$, $a = 0{,}8$.** Se o ruído deixar $Y - w_A$ positivo, `sup_equipes` sai em $0{,}8\,\Delta$ (o limite de interesse) e `unida` em $0{,}379\,\Delta$. As duas passam como "fronteira nula", e a coluna "Maior erro" desse tipo pode mostrar algo da ordem de 1e-8. O item "zero contra zero" do "Alcance" continua adequado.
- **O2. Grade de 60 pontos.** Com razão 1,42 entre pontos, a verificação de intervalo inicial de `maior_aliquota` não veria uma lacuna estreita de alíquotas sem equilíbrio de defesa abaixo de $\bar\tau$. Os testes perfil a perfil em 0,20, 0,45 e 0,90 da fronteira acrescentam três pontos por valor de $a$.
- **O3. Margens estreitas, todas previstas para passar.** Valor do segundo pico: erro de 4,7e-5 contra 5,1e-5. Razão com massa fixa em $a = 0{,}9$: 0,3549 contra "0,35", erro de 0,0049 contra 0,0051. Conjuntos de perfis: as margens de 0,5% a 3% listadas na resposta 2. Pivotalidade no primeiro ponto da grade: 2,7 vezes a folga.
- **O4. Coincidência conferida.** No cenário com $c = 0{,}01$, em $a = 0{,}65$, $0{,}80$ e $0{,}90$, $\tau = \underline\tau/2 = 0{,}5/s$ põe o esforço de dissuadir sozinha em 0,5, que é o ponto 200 da grade de desvios (`PASSOS_DESVIO = 400`). Se $s$ numérico superar o fechado por menos de $2 \cdot 10^{-11}/\delta$, a folga conta esse ponto como dissuasão a custo menor; o ganho é de no máximo 1,2e-12, abaixo de `TOL_PAYOFF`. Com `PASSOS_DESVIO = 401` a coincidência some.
- **Estilo.** 68 linhas passam de 99 colunas. Os nomes das comparações saem sem acento ("aliquota", "nao", "equilibrio") num relatório acentuado e aparecem assim na lista de falhas. A data do cabeçalho do relatório é um literal. O "menor valor de $Y - w_A$ na grade" impresso para $\chi < 3$ é o da borda $a = 0{,}001$ (cerca de 0,00025), que informa pouco; o mínimo relevante é o do vale em $a_\chi$.

### Observações sobre a nota (fora da nota do script)

- **N4. Fronteira inferior quando o teto é o que vale.** A linha 91 da nota diz que todo equilíbrio em estratégias puras é de defesa se e só se $\tau < \underline\tau$. Quando o segundo termo do mínimo é o que vale ($\underline\tau = 1/\max\{1,s\}$), em $\tau = \underline\tau$ a equipe sozinha dissuade com esforço 1 e ganho estritamente positivo, o perfil sem esforço deixa de ser equilíbrio, e a equivalência vale com $\tau \le \underline\tau$. A minha sugestão N2 da primeira rodada não separou os dois casos. A frase da linha 93 já restringe a indiferença ao primeiro termo; falta dizer que no outro caso a desigualdade é fraca. Custa meia frase; sem ela, o enunciado erra num único ponto, num caso que não ocorre no painel da seção 5. O script não depende disso (testa em 0,9 e 1,1 da fronteira).
- A linha 169 da nota ainda diz "Script: não escrito"; atualizar depois da execução.

### Valores esperados na execução (contas à mão)

Substituem os da primeira rodada.

**Contagem**: 1275 comparações, nenhuma falha esperada.

| Tipo | Entradas |
|---|---|
| economia | 72 |
| barganha | 144 |
| aliquota | 24 |
| n* | 48 |
| fronteira | 184 |
| fronteira: condição necessária | 46 |
| fronteira nula | 10 |
| limiar | 24 |
| interesse | 5 |
| perfil | 410 |
| misto | 123 |
| misto: desvios | 41 |
| nota | 144 |
| execução | 0 |

Por cenário, na ordem de `CENARIOS`: 360, 226, 214, 156, 155, 154; mais 10 dos itens fora das tabelas. Pares ($a$, $\tau$) nos testes perfil a perfil: 28 por cenário e 24 em $\chi = 4$, com $a = 0{,}80$ listado como pulado.

**Painel da nota**: as duas tabelas devem repetir as da seção 5 em todas as casas. A coluna nova "$\bar\tau$ (equipes, teste de Nash)" deve coincidir com a do grupo unido nas quatro casas: 0,0664; 0,0784; 0,0769; 0,0484; 0,0974; 0,1083; 0,0705; 0,0214.

**Limiares**: os da tabela da primeira rodada, sem a coluna $a_4$; $a_m = 0{,}6667$ nos três valores de $\chi$; em $\chi = 4$, $a_0 = 0{,}6667$ e $a' = 0{,}8000$.

**Extremos de $\bar\tau$**: primeiro pico em 0,4444 com 0,0800; vale em 0,6000 com 0,0484; segundo pico em 0,6927 com 0,10855.

**Perfis de defesa, painel da nota** (equipes ativas em equilíbrio):

| $a$ | $0{,}20\,\bar\tau$ | $0{,}45\,\bar\tau$ | $0{,}90\,\bar\tau$ | $1{,}05\,\bar\tau$ |
|---|---|---|---|---|
| 0,30 | 1 | 1 | 1 | nenhum |
| 0,45 | 1, 2 | 1, 2 | 2 | nenhum |
| 0,55 | 1, 2, 3 | 2, 3 | 3 | nenhum |
| 0,58 | 1, 2, 3, 4 | 2, 3, 4 | 3, 4 | nenhum |
| 0,65 | 2, 3, 4 | 3, 4 | 4 | nenhum |
| 0,80 | 2, 3, 4 | 3, 4 | 4 | nenhum |
| 0,90 | 2, 3, 4 | 3, 4 | 4 | nenhum |

No cenário com $c = 0{,}01$, em $a = 0{,}80$ e $0{,}90$ (fronteira no teto): 1, 2, 3, 4; depois 2, 3, 4; depois 4; depois nenhum.

**Equilíbrio misto, painel da nota**: as seis linhas da tabela da primeira rodada, mais $a = 0{,}90$ com $\tau = 0{,}00068$, $x = 0{,}4996$ e probabilidade 0,3964.

**Tempo**: estimo de meio minuto a dois minutos (cerca de 10 milhões de avaliações de `oposicao`, 6 milhões delas no painel com a varredura de Nash).

### O que não pude verificar nesta rodada

- **Execução.** O script não foi rodado. As respostas 1 a 3 são análise à mão do código e de contas com quatro a seis casas.
- **Sinal do ruído.** O sinal do erro da seção áurea em $a = 0{,}5$ ($\chi = 2{,}5$) e em $a = 0{,}8$ ($\chi = 4$) só a execução revela. Analisei os dois sinais nos dois pontos, e em todos a comparação passa.
- **Limite de erro da seção áurea.** O valor de 8e-9 da largura do intervalo vem do teste em isolamento da revisão de 12/12 do script anterior, cuja rotina é a mesma. Com o triplo desse erro, o pior erro relativo de fronteira seria 2,5e-6, ainda abaixo de 1e-5.
- **Conferências por máquina.** `shasum -a 256` e `wc -l` sobre o script e a nota. Dois comandos `python3 -I -c` que leem o script como texto e chamam `ast.parse`, sem importar nem executar nada dele: o primeiro confirmou ausência de erro de sintaxe, 51 funções, todas com docstring e anotação de retorno, e 68 linhas com mais de 99 colunas; o segundo percorreu a árvore sintática e não achou nome lido sem definição, variável atribuída e nunca lida (fora os campos de `Cenario` e `Comparacao`, lidos como atributos) nem import sem uso. `ruff`, `pyflakes` e `mypy` não estão instalados; erros de tipo foram procurados só por leitura.
- **Tempo de execução.** Estimativa por contagem de chamadas.
- **Modelagem da nota.** Fora desta revisão, como na primeira rodada.
