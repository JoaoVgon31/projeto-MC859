# Backtracking exato (artigo) vs. v1/v2/v3 (seed_base=42, tipo=2)

Mesmas seeds de `resultados/seeds.json` (`seed = 42 + n`). Algoritmo exato de
backtracking baseado em Muñoz et al. (2005, seção 3.3) — ver `backtracking.py`
e `experimento_backtracking.py`.

| n | v1 (bigM) | v2 (heurística+bigM) | v3 (sem bigM/callback) | backtracking (artigo) |
|---|---|---|---|---|
| 5 | 5.0 / 0.00s | 5.0 / 0.00s | 5.0 / 0.02s | 5 / 0.09s |
| 6 | 6.0 / 0.00s | 6.0 / 0.00s | 6.0 / 0.04s | 6 / 0.09s |
| 7 | 7.0 / 0.00s | 7.0 / 0.00s | 7.0 / 0.07s | 7 / 0.09s |
| 10 | 9.0 / 0.01s | 9.0 / 0.00s | 9.0 / 0.16s | 9 / 0.09s |
| 15 | 12.0 / 0.22s | 12.0 / 0.09s | 12.0 / 4.79s | 12 / 26.92s |
| 20 | 14.0 / 1.11s | 14.0 / 0.77s | 14.0 / 17.76s | 14 / **284.45s** |
| 25 | 15.0 / 2.19s | 15.0 / 1.48s | 15.0 / 42.74s | — / **estourou 900s** |

(Valores de v1/v2 vêm de `resultados/comparativo-v1-v2/resumo.md`; valores de
v3 vêm de `resultados/v3-sem-bigm-callback/resumo.md`. Valores de
backtracking vêm de `resultados_backtracking.csv` nesta mesma pasta.)

## Conclusões

**Corretude:** todos os quatro métodos concordam no número cromático ótimo em
todo `n` onde o backtracking terminou (5 a 20), e v1/v2/v3 concordam em 15
para `n=25` (onde o backtracking estourou o tempo). Isso valida cruzadamente
a implementação de `backtracking.py` — inclusive reproduzindo exatamente o
resultado do Exemplo 3.1 do artigo (`χ_{d,f}=5` para a instância de 6 nós do
problema de exames).

**Desempenho:** o backtracking não escala. Em `n=20` ele já é ~250x mais
lento que v1 e ~370x mais lento que v2; em `n=25` as três formulações de PLI
resolvem em segundos enquanto o backtracking estoura os 15 minutos. Isso
confirma a própria conclusão do artigo (seção 4): o backtracking exato é
adequado apenas para instâncias pequenas, e abordagens de PLI/heurísticas são
necessárias para instâncias maiores — o mesmo padrão observado nos
experimentos de v1/v2/v3 deste repositório.

## Nota de execução

A rodada aqui foi feita com outro experimento (v1/v3 callback) competindo por
CPU no mesmo momento (~550% de uso por outro processo). Os tempos absolutos
podem estar levemente inflados por contenção, mas a conclusão qualitativa
(diferença de ordens de grandeza vs. PLI) não é afetada por esse ruído.
