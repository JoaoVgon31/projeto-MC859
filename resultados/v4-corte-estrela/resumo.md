# Resultados v4 (corte estrela) — seed_base=42, tipo=2

Mesmas seeds e tamanhos de `resultados/v3-sem-bigm-callback/` (já na `main`), para comparação direta linha a linha.

| n | seed | objetivo | gap (%) | tempo (s) | lazy constraints |
|---|---|---|---|---|---|
| 5 | 47 | 5.0 | 0.0 | 0.63 | 31 |
| 6 | 48 | 6.0 | 0.0 | 0.02 | 48 |
| 7 | 49 | 7.0 | 0.0 | 0.05 | 128 |
| 10 | 52 | 9.0 | 0.0 | 0.25 | 371 |
| 15 | 57 | 12.0 | 0.0 | 1.35 | 1205 |
| 20 | 62 | 14.0 | 0.0 | 15.45 | 2623 |
| 25 | 67 | 15.0 | 0.0 | 14.7 | 5000 |
| 30 | 72 | 17.0 | 0.0 | 514.18 | 11225 |
| 35 | 77 | 21.0 | 38.0952 | 900.0 | 13467 |
| 40 | 82 | 24.0 | 37.5 | 900.01 | 24713 |

## Conclusão

A v4 (corte estrela) substitui o corte par-a-par da v3 por um corte que
proíbe de uma vez toda a janela de cores conflitantes, em vez de uma cor
por vez. Comparando com v1 (Big-M), v2 (heurística gulosa + Big-M por
restrição) e v3 (sem Big-M, corte par-a-par) nos tamanhos onde a v3 tinha
piorado:

| n | v1 (obj / gap) | v2 (obj / gap) | v3 (obj / gap) | v4 (obj / gap) |
|---|---|---|---|---|
| 30 | 17.0 / 0.0% | 17.0 / 0.0% | 18.0 / 11.11% | 17.0 / 0.0% |
| 35 | 19.0 / 15.79% | 20.0 / 40.0% | 21.0 / 33.33% | 21.0 / 38.10% |
| 40 | 23.0 / 47.83% | 22.0 / 45.45% | 32.0 / 59.38% | 24.0 / 37.5% |

**A hipótese se confirma parcialmente, com um resultado nuançado:**

- **n=30**: ganho grande. A v3 batia o limite de 900s com gap 11.11%; a v4
  **prova o ótimo** (gap 0%) em 514s, igualando v1 e v2 exatamente.
- **n=35**: sem melhora. A v4 encontra o mesmo objetivo que a v3 (21), mas
  com gap ligeiramente pior (38.10% vs 33.33%) — o corte mais forte não
  ajudou nesse tamanho específico.
- **n=40**: ganho grande. A v4 chega bem mais perto de v1/v2 (objetivo 24,
  contra 32 da v3; gap 37.5%, contra 59.38% da v3) — o corte mais forte
  reduziu o número de rodadas de separação necessárias.

O ganho de n=30 vem de uma redução real no número de nós de
branch-and-bound explorados (ex.: em n=25, que já converge em ambas as
versões, a v4 explora 41114 nós contra 142513 da v3) — não de uma redução
no custo do callback de separação em si: os próprios logs mostram apenas
~3 segundos gastos dentro do callback num limite de 900s, tanto na v3
quanto na v4, então a hipótese original (de que o custo de separação seria
o gargalo) não se confirma. Em n=35, a v4 também explora menos nós que a
v3, mas cada nó custa mais iterações de simplex (o corte agregado deixa o
LP mais denso), e o bound final fica pior (13 vs 14) — é essa troca,
não o custo de separação, que explica a ausência de melhora nesse tamanho.

Em resumo: o corte estrela não é uma solução completa (ainda há folga em
n=35/40 pra chegar no ótimo de v1/v2), mas desloca claramente o ponto onde
o modelo sem Big-M deixa de competir — de "já perde a partir de n=30"
(v3) para "ainda compete bem em n=30 e n=40, com uma exceção em n=35".
