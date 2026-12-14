# Exemplo de capacidade disruptiva: resultados numéricos

Gerado por `model/verificar_exemplo_capacidade_disruptiva.py`. Modelo em `model/exemplo_capacidade_disruptiva.md`.

Parâmetros das tabelas: alpha = 0.75, c = 1.0, d_S = 0, G_0 = 0. Emprego total igual a 1 em todas as linhas.

Teto: maior alíquota que a oposição consegue defender. Equilíbrio: o menor entre o teto e o ideal do mediano. Termo ativo: o que determina o equilíbrio.

## theta = 0.0 (parcela dos trabalhadores no excedente: beta = 0.5)

- A deixa de ser maioria em a_m = 0.6667 (fórmula: 0.6667).
- O salário de A alcança a renda média em a_0 = 0.6667 (fórmula: 0.6667).

| a | Serviços (s) | Salário em A | Renda média Y | Lucro | Capacidade M_A | Mediano | Ideal do mediano | Teto, três grupos | Equilíbrio, três grupos | Termo ativo | Teto, federação única | Equilíbrio, federação única | Termo ativo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.250 | 1.000 | 1.000 | 0.000 | 0.000 | A | 0.000 | n.d. | 0.000 | ideal nulo | n.d. | 0.000 | ideal nulo |
| 0.10 | 0.270 | 1.056 | 1.081 | 0.041 | 0.002 | A | 0.024 | 0.025 | 0.024 | ideal do mediano | 0.045 | 0.024 | ideal do mediano |
| 0.20 | 0.294 | 1.125 | 1.176 | 0.088 | 0.011 | A | 0.044 | 0.047 | 0.044 | ideal do mediano | 0.094 | 0.044 | ideal do mediano |
| 0.30 | 0.323 | 1.214 | 1.290 | 0.145 | 0.031 | A | 0.059 | 0.066 | 0.059 | ideal do mediano | 0.147 | 0.059 | ideal do mediano |
| 0.40 | 0.357 | 1.333 | 1.429 | 0.214 | 0.071 | A | 0.067 | 0.078 | 0.067 | ideal do mediano | 0.207 | 0.067 | ideal do mediano |
| 0.50 | 0.400 | 1.500 | 1.600 | 0.300 | 0.150 | A | 0.063 | 0.077 | 0.063 | ideal do mediano | 0.273 | 0.063 | ideal do mediano |
| 0.60 | 0.455 | 1.750 | 1.818 | 0.409 | 0.307 | A | 0.037 | 0.048 | 0.037 | ideal do mediano | 0.346 | 0.037 | ideal do mediano |
| 0.70 | 0.526 | 2.167 | 2.105 | 0.553 | 0.645 | S | 0.525 | 0.000 | 0.000 | sem interesse | 0.429 | 0.429 | dissuasão |
| 0.80 | 0.625 | 3.000 | 2.500 | 0.750 | 1.500 | S | 0.600 | 0.000 | 0.000 | sem interesse | 0.522 | 0.522 | dissuasão |
| 0.85 | 0.690 | 3.833 | 2.759 | 0.879 | 2.491 | S | 0.637 | 0.000 | 0.000 | sem interesse | 0.573 | 0.573 | dissuasão |
| 0.90 | 0.769 | 5.500 | 3.077 | 1.038 | 4.673 | S | 0.675 | 0.000 | 0.000 | sem interesse | 0.628 | 0.628 | dissuasão |
| 0.95 | 0.870 | 10.500 | 3.478 | 1.239 | 11.772 | S | 0.712 | 0.000 | 0.000 | sem interesse | 0.687 | 0.687 | dissuasão |

## theta = 0.5 (parcela dos trabalhadores no excedente: beta = 0.25)

- A deixa de ser maioria em a_m = 0.6667 (fórmula: 0.6667).
- O salário de A alcança a renda média em a_0 = 0.8889 (fórmula: 0.8889).

| a | Serviços (s) | Salário em A | Renda média Y | Lucro | Capacidade M_A | Mediano | Ideal do mediano | Teto, três grupos | Equilíbrio, três grupos | Termo ativo | Teto, federação única | Equilíbrio, federação única | Termo ativo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.250 | 1.000 | 1.000 | 0.000 | 0.000 | A | 0.000 | n.d. | 0.000 | ideal nulo | n.d. | 0.000 | ideal nulo |
| 0.10 | 0.270 | 1.028 | 1.081 | 0.061 | 0.001 | A | 0.049 | 0.011 | 0.011 | dissuasão | 0.016 | 0.016 | dissuasão |
| 0.20 | 0.294 | 1.062 | 1.176 | 0.132 | 0.003 | A | 0.097 | 0.022 | 0.022 | dissuasão | 0.035 | 0.035 | dissuasão |
| 0.30 | 0.323 | 1.107 | 1.290 | 0.218 | 0.008 | A | 0.142 | 0.036 | 0.036 | dissuasão | 0.059 | 0.059 | dissuasão |
| 0.40 | 0.357 | 1.167 | 1.429 | 0.321 | 0.018 | A | 0.183 | 0.050 | 0.050 | dissuasão | 0.089 | 0.089 | dissuasão |
| 0.50 | 0.400 | 1.250 | 1.600 | 0.450 | 0.038 | A | 0.219 | 0.066 | 0.066 | dissuasão | 0.129 | 0.129 | dissuasão |
| 0.60 | 0.455 | 1.375 | 1.818 | 0.614 | 0.077 | A | 0.244 | 0.082 | 0.082 | dissuasão | 0.182 | 0.182 | dissuasão |
| 0.70 | 0.526 | 1.583 | 2.105 | 0.829 | 0.161 | S | 0.525 | 0.094 | 0.094 | dissuasão | 0.260 | 0.260 | dissuasão |
| 0.80 | 0.625 | 2.000 | 2.500 | 1.125 | 0.375 | S | 0.600 | 0.087 | 0.087 | dissuasão | 0.333 | 0.333 | limite físico |
| 0.85 | 0.690 | 2.417 | 2.759 | 1.319 | 0.623 | S | 0.637 | 0.058 | 0.058 | dissuasão | 0.333 | 0.333 | limite físico |
| 0.90 | 0.769 | 3.250 | 3.077 | 1.558 | 1.168 | S | 0.675 | 0.000 | 0.000 | sem interesse | 0.333 | 0.333 | limite físico |
| 0.95 | 0.870 | 5.750 | 3.478 | 1.859 | 2.943 | S | 0.712 | 0.000 | 0.000 | sem interesse | 0.333 | 0.333 | limite físico |

## Conferência

- 840 comparações registradas, detalhadas por tipo abaixo; 0 fora da tolerância.
- Economia, barganha, identidade contábil, ideal do mediano e limiares não dependem de c: nos cenários de verificação com theta = 0 e theta = 0,5 essas comparações repetem as dos painéis.
- Por tipo: barganha: 180; capacidade: 60; economia: 240; equilibrio: dissuasão: 44; equilibrio: ideal do mediano: 23; equilibrio: ideal nulo: 10; equilibrio: limite físico: 29; equilibrio: sem interesse: 14; ideal do mediano: 60; identidade contabil: 60; limiar: 10; teto de dissuasao: 110.
- Termo ativo nas alíquotas de equilíbrio, somando todos os cenários: federação única: dissuasão: 20; federação única: ideal do mediano: 16; federação única: ideal nulo: 5; federação única: limite físico: 19; três grupos: dissuasão: 24; três grupos: ideal do mediano: 7; três grupos: ideal nulo: 5; três grupos: limite físico: 10; três grupos: sem interesse: 14.
- Pior caso relativo à tolerância: equilibrio tres grupos (a=0.4, theta=0.5, c=0.25), erro 8.99e-06 (tolerância 1.47e-05).
- Testes sem fórmula fechada: pagamentos laterais em toda a grade de alíquotas até o ideal do trabalhador de serviços (V_S > 0, sobra do proprietário > 0 e ganho do proprietário acima do interesse somado dos trabalhadores); M_A crescente; teto da federação única não decrescente; teto de três grupos positivo antes de a_0 e zero depois; ideal do trabalhador de serviços crescente. Falhas: 0.

## Apêndice: cenários só de verificação

Não entram na nota. Servem para conferir as fórmulas com c diferente de 1 e com o limite físico ativo.

### theta = 0.0, c = 4.0

- A deixa de ser maioria em a_m = 0.6667 (fórmula: 0.6667).
- O salário de A alcança a renda média em a_0 = 0.6667 (fórmula: 0.6667).

| a | Serviços (s) | Salário em A | Renda média Y | Lucro | Capacidade M_A | Mediano | Ideal do mediano | Teto, três grupos | Equilíbrio, três grupos | Termo ativo | Teto, federação única | Equilíbrio, federação única | Termo ativo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.250 | 1.000 | 1.000 | 0.000 | 0.000 | A | 0.000 | n.d. | 0.000 | ideal nulo | n.d. | 0.000 | ideal nulo |
| 0.10 | 0.270 | 1.056 | 1.081 | 0.041 | 0.001 | A | 0.024 | 0.010 | 0.010 | dissuasão | 0.020 | 0.020 | dissuasão |
| 0.20 | 0.294 | 1.125 | 1.176 | 0.088 | 0.003 | A | 0.044 | 0.020 | 0.020 | dissuasão | 0.044 | 0.044 | ideal do mediano |
| 0.30 | 0.323 | 1.214 | 1.290 | 0.145 | 0.008 | A | 0.059 | 0.029 | 0.029 | dissuasão | 0.073 | 0.059 | ideal do mediano |
| 0.40 | 0.357 | 1.333 | 1.429 | 0.214 | 0.018 | A | 0.067 | 0.035 | 0.035 | dissuasão | 0.107 | 0.067 | ideal do mediano |
| 0.50 | 0.400 | 1.500 | 1.600 | 0.300 | 0.038 | A | 0.063 | 0.036 | 0.036 | dissuasão | 0.150 | 0.063 | ideal do mediano |
| 0.60 | 0.455 | 1.750 | 1.818 | 0.409 | 0.077 | A | 0.037 | 0.023 | 0.023 | dissuasão | 0.204 | 0.037 | ideal do mediano |
| 0.70 | 0.526 | 2.167 | 2.105 | 0.553 | 0.161 | S | 0.525 | 0.000 | 0.000 | sem interesse | 0.276 | 0.276 | dissuasão |
| 0.80 | 0.625 | 3.000 | 2.500 | 0.750 | 0.375 | S | 0.600 | 0.000 | 0.000 | sem interesse | 0.375 | 0.375 | dissuasão |
| 0.85 | 0.690 | 3.833 | 2.759 | 0.879 | 0.623 | S | 0.637 | 0.000 | 0.000 | sem interesse | 0.440 | 0.440 | dissuasão |
| 0.90 | 0.769 | 5.500 | 3.077 | 1.038 | 1.168 | S | 0.675 | 0.000 | 0.000 | sem interesse | 0.519 | 0.519 | dissuasão |
| 0.95 | 0.870 | 10.500 | 3.478 | 1.239 | 2.943 | S | 0.712 | 0.000 | 0.000 | sem interesse | 0.620 | 0.620 | dissuasão |

### theta = 0.5, c = 0.25

- A deixa de ser maioria em a_m = 0.6667 (fórmula: 0.6667).
- O salário de A alcança a renda média em a_0 = 0.8889 (fórmula: 0.8889).

| a | Serviços (s) | Salário em A | Renda média Y | Lucro | Capacidade M_A | Mediano | Ideal do mediano | Teto, três grupos | Equilíbrio, três grupos | Termo ativo | Teto, federação única | Equilíbrio, federação única | Termo ativo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.250 | 1.000 | 1.000 | 0.000 | 0.000 | A | 0.000 | n.d. | 0.000 | ideal nulo | n.d. | 0.000 | ideal nulo |
| 0.10 | 0.270 | 1.028 | 1.081 | 0.061 | 0.002 | A | 0.049 | 0.032 | 0.032 | dissuasão | 0.045 | 0.045 | dissuasão |
| 0.20 | 0.294 | 1.062 | 1.176 | 0.132 | 0.011 | A | 0.097 | 0.067 | 0.067 | dissuasão | 0.096 | 0.096 | dissuasão |
| 0.30 | 0.323 | 1.107 | 1.290 | 0.218 | 0.031 | A | 0.142 | 0.103 | 0.103 | dissuasão | 0.155 | 0.142 | ideal do mediano |
| 0.40 | 0.357 | 1.167 | 1.429 | 0.321 | 0.071 | A | 0.183 | 0.142 | 0.142 | dissuasão | 0.224 | 0.183 | ideal do mediano |
| 0.50 | 0.400 | 1.250 | 1.600 | 0.450 | 0.150 | A | 0.219 | 0.182 | 0.182 | dissuasão | 0.305 | 0.219 | ideal do mediano |
| 0.60 | 0.455 | 1.375 | 1.818 | 0.614 | 0.307 | A | 0.244 | 0.218 | 0.218 | dissuasão | 0.333 | 0.244 | ideal do mediano |
| 0.70 | 0.526 | 1.583 | 2.105 | 0.829 | 0.645 | S | 0.525 | 0.240 | 0.240 | dissuasão | 0.333 | 0.333 | limite físico |
| 0.80 | 0.625 | 2.000 | 2.500 | 1.125 | 1.500 | S | 0.600 | 0.210 | 0.211 | dissuasão | 0.333 | 0.333 | limite físico |
| 0.85 | 0.690 | 2.417 | 2.759 | 1.319 | 2.491 | S | 0.637 | 0.137 | 0.137 | dissuasão | 0.333 | 0.333 | limite físico |
| 0.90 | 0.769 | 3.250 | 3.077 | 1.558 | 4.673 | S | 0.675 | 0.000 | 0.000 | sem interesse | 0.333 | 0.333 | limite físico |
| 0.95 | 0.870 | 5.750 | 3.478 | 1.859 | 11.772 | S | 0.712 | 0.000 | 0.000 | sem interesse | 0.333 | 0.333 | limite físico |

### theta = 0.8, c = 0.01

- A deixa de ser maioria em a_m = 0.6667 (fórmula: 0.6667).
- O salário de A alcança a renda média em a_0 = 0.9630 (fórmula: 0.9630).

| a | Serviços (s) | Salário em A | Renda média Y | Lucro | Capacidade M_A | Mediano | Ideal do mediano | Teto, três grupos | Equilíbrio, três grupos | Termo ativo | Teto, federação única | Equilíbrio, federação única | Termo ativo |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.250 | 1.000 | 1.000 | 0.000 | 0.000 | A | 0.000 | n.d. | 0.000 | ideal nulo | n.d. | 0.000 | ideal nulo |
| 0.10 | 0.270 | 1.011 | 1.081 | 0.073 | 0.009 | A | 0.065 | 0.074 | 0.065 | ideal do mediano | 0.087 | 0.065 | ideal do mediano |
| 0.20 | 0.294 | 1.025 | 1.176 | 0.159 | 0.044 | A | 0.129 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.30 | 0.323 | 1.043 | 1.290 | 0.261 | 0.124 | A | 0.192 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.40 | 0.357 | 1.067 | 1.429 | 0.386 | 0.286 | A | 0.253 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.50 | 0.400 | 1.100 | 1.600 | 0.540 | 0.600 | A | 0.313 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.60 | 0.455 | 1.150 | 1.818 | 0.736 | 1.227 | A | 0.367 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.70 | 0.526 | 1.233 | 2.105 | 0.995 | 2.579 | S | 0.525 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.80 | 0.625 | 1.400 | 2.500 | 1.350 | 6.000 | S | 0.600 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.85 | 0.690 | 1.567 | 2.759 | 1.583 | 9.966 | S | 0.637 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.90 | 0.769 | 1.900 | 3.077 | 1.869 | 18.692 | S | 0.675 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
| 0.95 | 0.870 | 2.900 | 3.478 | 2.230 | 47.087 | S | 0.712 | 0.111 | 0.111 | limite físico | 0.111 | 0.111 | limite físico |
