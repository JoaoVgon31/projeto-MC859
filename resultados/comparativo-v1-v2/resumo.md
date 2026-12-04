# Comparação v1 x v2 (seed=42, tipo=2)

| n | obj v1 | gap v1 | t v1 (s) | obj v2 | gap v2 | t v2 (s) | mesmo ótimo? |
|---|---|---|---|---|---|---|---|
| 5 | 5.0 | 0.0% | 0.0 | 5.0 | 0.0% | 0.0 | sim |
| 6 | 6.0 | 0.0% | 0.0 | 6.0 | 0.0% | 0.0 | sim |
| 7 | 7.0 | 0.0% | 0.0 | 7.0 | 0.0% | 0.0 | sim |
| 10 | 9.0 | 0.0% | 0.01 | 9.0 | 0.0% | 0.0 | sim |
| 15 | 12.0 | 0.0% | 0.22 | 12.0 | 0.0% | 0.09 | sim |
| 20 | 14.0 | 0.0% | 1.11 | 14.0 | 0.0% | 0.77 | sim |
| 25 | 15.0 | 0.0% | 2.19 | 15.0 | 0.0% | 1.48 | sim |
| 30 | 17.0 | 0.0% | 57.37 | 17.0 | 0.0% | 334.84 | sim |
| 35 | 19.0 | 15.7895% | 900.0 | 20.0 | 40.0% | 900.0 | NÃO |
| 40 | 23.0 | 47.8261% | 900.0 | 22.0 | 45.4545% | 900.0 | NÃO |

## Nota sobre n=50 e n=75

A comparação foi interrompida deliberadamente após n=40. A partir de n=35,
nenhuma das duas versões prova otimalidade dentro do limite de 900s — o
"objetivo" reportado é apenas a melhor solução encontrada até o timeout, não
um valor ótimo comprovado. Em n=35 e n=40 as duas versões já divergem no
incumbente encontrado (ver tabela), confirmando esse comportamento. Como
n=50 e n=75 são estritamente maiores e mais difíceis, é esperado que
repitam o mesmo padrão (ambas no timeout, incumbentes não diretamente
comparáveis) sem agregar informação nova — por isso não foram executadas,
economizando ~1h de tempo de Gurobi.

Os resultados realmente comparáveis (ambas as versões provam o ótimo) são
os de **n ≤ 30**.

## Recheck do outlier em n=30

Suspeita de contenção de CPU (outros processos rodando em paralelo durante
a rodada original). Re-executado n=30 isoladamente, com a mesma seed, em
máquina ociosa (load average caiu de ~10 para ~2 antes do recheck).

Resultado do recheck: v1=57.44s, v2=340.85s (original: 57.37s, 334.84s) —
praticamente idêntico, mesmo ótimo (17.0, gap 0% nas duas). Confirma que o
resultado é reproduzível e não é artefato de contenção: é um comportamento
real do branch-and-bound do Gurobi reagindo de forma não-monótona à
reformulação (ver `recheck-n30/v1.log` e `recheck-n30/v2.log`).
