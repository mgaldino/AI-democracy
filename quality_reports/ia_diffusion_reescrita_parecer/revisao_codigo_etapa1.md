# Revisão do código da reescrita, antes da execução

Revisor: sessão principal. Código escrito pelo agente implementador (Sonnet 5.6). Critérios das skills review-python e review-r, lidos os trechos novos e as funções que eles chamam.

## model/ia_duas_artigo.py. Nota: A
- 🔴 Nenhum problema.
- `partner_payoff`: a soma 2·ganho + nB − n²/2 + (1−n)h + (1−q)L − πca²/2 equivale à fórmula do verificador, 2k + h + 2(nB − n²/2) − qL − πca²/2, porque L = n(B+h) − n²/2. Índices do estado conferidos em `ia_permanente.py:155-165`.
- `write_thresholds`: restaura `ip.lines` depois de construir os mercados do painel B, portanto não altera o relatório. As asserções ligam os dois painéis ao que o texto afirma.
- `verify_full_sets`: usa o isolamento exato de raízes; tolerância de 5e-5 compatível com quatro decimais.
- `verify_closed_form_instance`: usa os extremos do intervalo para limitar a concessão aberta, crescente em n. Correto.
- 🟡 A função `check_envelope` e as demais permanecem como estavam.

## model/ia_reversao_certificado.py. Nota: B+
- 🔴 Nenhum problema. As cotas de F(0,1), F'/F e T_C(0,2004) são as do texto.
- 🟡 Em `closed_schedule`, `forced(BO, .1134) < 0 < .1134 - .1132` tem uma segunda desigualdade trivial, que não testa nada. Retirar.
- 🟡 O comentário diz que as cotas em 0,1 valem em todo o intervalo; elas valem de 0,1 a 1, o que cobre também as participações entre 0,1132 e a borda inferior. O texto pode usar isso.

## model/figuras_ia_duas.R. Nota: A-
- 🔴 Nenhum problema. `stopifnot` cobre nomes, tipos, NA esperado e intervalo.
- 🟡 Posição de rótulos e sobreposição com a faixa sombreada só se confere na figura pronta.
- 🟢 Semente e pacotes não se aplicam.

## Rodada 2, revista antes da execução
- `model/ia_reversao_certificado.py`: desigualdade trivial retirada; docstring agora diz [0,1, 0,21], que é o que as cotas mostram. Nota: A.
- `model/figuras_ia_duas.R`: escala vertical comum (0,605 a 0,720) nos dois painéis, faixa entre max M_C e min M_O calculada dos dados e protegida por `stopifnot`; o detalhe tem escala própria e verifica que a curva cabe nela. Sem mudança de cálculo. Nota: A-, com posição de rótulos a conferir na figura.

## Rodada 3, revista antes da execução
- `model/figuras_ia_duas.R`: só posições do detalhe e de rótulos, e altura da Figura 4 (3,55 pol). Sem mudança de dados ou de cálculo. Nota: A.

## Ajustes finais das figuras
- `model/figuras_ia_duas.R`: duas mudanças de posição e tamanho de rótulo no painel B da Figura 4. Sem mudança de dados ou de cálculo. Nota: A.
- Pipeline `sh model/reproduzir_ia_duas.sh` executado depois de cada mudança, sem falha de asserção.
