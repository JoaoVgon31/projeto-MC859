def decodificar_cor(xvals):
    for idx, val in enumerate(xvals):
        if val > 0.5:
            return idx + 1
    raise ValueError("Nenhuma cor ativa encontrada em xvals")


def encontrar_violacoes(cores, matriz_f):
    n = len(cores)
    violacoes = []
    for i in range(n):
        for j in range(i + 1, n):
            f_ij = matriz_f[i][j]
            if f_ij > 0 and abs(cores[i] - cores[j]) < f_ij:
                violacoes.append((i, cores[i], j, cores[j]))
    return violacoes
