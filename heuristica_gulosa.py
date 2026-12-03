def colorir_guloso(matriz_f):
    n = len(matriz_f)
    ordem = sorted(range(n), key=lambda i: sum(matriz_f[i]), reverse=True)

    cores = {}
    for i in ordem:
        cor_candidata = 1
        while True:
            conflito = False
            for j, cor_j in cores.items():
                f_ij = matriz_f[i][j]
                if f_ij > 0 and abs(cor_candidata - cor_j) < f_ij:
                    conflito = True
                    break
            if not conflito:
                cores[i] = cor_candidata
                break
            cor_candidata += 1

    limite_heuristico = max(cores.values())
    return cores, limite_heuristico
