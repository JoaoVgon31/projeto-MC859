import itertools


def resolver_forca_bruta(matriz, limite_max_cores=15):
    n = len(matriz)

    for k in range(1, limite_max_cores + 1):
        cores_disponiveis = range(1, k + 1)

        for combinacao in itertools.product(cores_disponiveis, repeat=n):
            valido = True
            for i in range(n):
                for j in range(i + 1, n):
                    if abs(combinacao[i] - combinacao[j]) < matriz[i][j]:
                        valido = False
                        break
                if not valido:
                    break

            if valido:
                return k, combinacao

    return None, None
