import numpy as np


def gerar_grafo_fuzzy(n, tipo, seed=None):
    """
    Gera matriz de distâncias baseada nas probabilidades do artigo.
    Níveis: null=0, low=1, medium=2, high=3.

    Se `seed` for informado, fixa o RNG global do numpy antes de sortear,
    tornando a instância reprodutível (útil para comparar métodos diferentes
    na mesma instância).
    """
    if seed is not None:
        np.random.seed(seed)

    f_valores = [0, 1, 2, 3]

    if tipo == 1:
        probs = [1 / 2, 1 / 6, 1 / 6, 1 / 6]
    elif tipo == 2:
        probs = [1 / 4, 1 / 4, 1 / 4, 1 / 4]
    elif tipo == 3:
        probs = [1 / 6, 1 / 6, 1 / 3, 1 / 3]
    else:
        raise ValueError("Tipo deve ser 1, 2 ou 3")

    matriz = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(i + 1, n):
            val = np.random.choice(f_valores, p=probs)
            matriz[i][j] = val
            matriz[j][i] = val
    return matriz
