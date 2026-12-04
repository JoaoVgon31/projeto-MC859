# Resultados v3 (sem Big-M, via callback) — seed_base=42, tipo=2

Mesmas seeds de `resultados/seeds.json` (branch v2): `seed = seed_base + n`. Comparável com `resultados/comparativo-v1-v2/logs/<n>_nos_v1.log` quando as branches forem integradas.

| n | seed | objetivo | gap (%) | tempo (s) | lazy constraints |
|---|---|---|---|---|---|
| 5 | 47 | 5.0 | 0.0 | 0.02 | 77 |
| 6 | 48 | 6.0 | 0.0 | 0.04 | 123 |
| 7 | 49 | 7.0 | 0.0 | 0.07 | 376 |
| 10 | 52 | 9.0 | 0.0 | 0.16 | 873 |
| 15 | 57 | 12.0 | 0.0 | 4.79 | 3161 |
| 20 | 62 | 14.0 | 0.0 | 17.76 | 7759 |
| 25 | 67 | 15.0 | 0.0 | 42.74 | 14376 |
| 30 | 72 | 18.0 | 11.1111 | 900.0 | 22225 |
| 35 | 77 | 21.0 | 33.3333 | 900.0 | 36327 |
| 40 | 82 | 32.0 | 59.375 | 900.02 | 48132 |

## Conclusão

A v3 (sem Big-M, via callback) encontra o mesmo ótimo que v1 (Big-M) e v2
(heurística gulosa + Big-M por restrição) até n=25. A partir de n=30 ela
fica **pior** que ambas — não só mais lenta, mas com objetivo e gap piores
no mesmo limite de tempo (900s):

| n | v1 (obj / gap) | v2 (obj / gap) | v3 (obj / gap) |
|---|---|---|---|
| 30 | 17.0 / 0.0% | 17.0 / 0.0% | 18.0 / 11.11% |
| 35 | 19.0 / 15.79% | 20.0 / 40.0% | 21.0 / 33.33% |
| 40 | 23.0 / 47.83% | 22.0 / 45.45% | 32.0 / 59.38% |

(Valores de v1/v2 vêm de `resultados/comparativo-v1-v2/resumo.md` na branch
`worktree-v2-heuristica-bigm-por-restricao`, que usa a mesma seed fixa
`seed = 42 + n`. Essa branch ainda não foi mesclada nesta.)

O número de lazy constraints geradas cresce muito mais rápido que `n`
(77 em n=5, 48132 em n=40), sugerindo que o custo do callback de separação
é o gargalo, não a formulação em si — contrário à hipótese original de que
remover o Big-M ajudaria a performance.

**Atenção:** `resultados/v1-baseline-bigM/` (nesta mesma branch) contém
execuções **sem seed fixa** de uma etapa anterior — não é comparável a
estes resultados de v3. A comparação válida com v1/v2 é a tabela acima,
que usa a mesma seed em todas as três versões.
