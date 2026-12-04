def _greedycol(v0, C, cmax, n, matriz_f):
    """
    Traducao do procedimento greedycol (Munoz et al., 2005, p. 218),
    0-indexada. Colore os nos v0..n-1 gulosamente (menor cor < cmax
    compativel com os nos ja coloridos), retrocedendo quando um no nao
    pode ser colorido. Muta C in place.

    Retorna (vmax, cmax):
    - sucesso (todos os n nos coloridos): cmax = maior cor usada, vmax =
      indice do primeiro no que recebeu essa cor maxima.
    - falha (retrocesso ultrapassa v0): cmax inalterado, vmax = None.
    """
    istop = False
    i = v0
    c = C[i] + 1
    while not istop:
        j = 0
        while j < i:
            if abs(c - C[j]) < matriz_f[i][j]:
                c += 1
                j = 0
                if c >= cmax:
                    break
            else:
                j += 1
        if c < cmax:
            C[i] = c
            i += 1
            c = 1
            if i > n - 1:
                istop = True
        else:
            if i <= v0:
                istop = True
            else:
                while i > v0 and C[i - 1] >= cmax - 1:
                    i -= 1
                i -= 1
                c = C[i] + 1
                if i < v0:
                    istop = True

    vmax = None
    if i > n - 1:
        cmax = 0
        for idx in range(n):
            if C[idx] > cmax:
                cmax = C[idx]
                vmax = idx
    return vmax, cmax


def resolver_backtracking(matriz_f, limite_max_cores=None):
    """
    Resolve o problema de (d,f)-coloracao estendida via o algoritmo exato
    de Munoz et al. (2005, secao 3.3): uma primeira coloracao gulosa
    (greedycol) seguida de um laco de melhoria que tenta reduzir o numero
    de cores retrocedendo a partir do no de cor maxima.

    matriz_f: matriz n x n de f(mu_ij) (mesma convencao de pli.py).
    limite_max_cores: limite superior inicial de cores; default
        1 + (n-1)*3 (mesmo limitante trivial de pli.py, sempre viavel).

    Retorna (chrnum, coloracao): chrnum = numero cromatico (d,f)
        encontrado; coloracao = tupla de n cores (1-indexadas), na ordem
        dos nos de matriz_f. Retorna (None, None) se nenhuma coloracao for
        encontrada dentro de limite_max_cores.
    """
    n = len(matriz_f)
    if limite_max_cores is None:
        limite_max_cores = 1 + (n - 1) * 3
    k = limite_max_cores

    C = [0] * n
    vmax, cmax = _greedycol(0, C, k + 1, n, matriz_f)
    if vmax is None or cmax > k:
        return None, None

    chrnum = cmax
    col = list(C)
    vm = vmax - 1
    while vm >= 0:
        if C[vm] < chrnum - 1:
            vmax2, cmax2 = _greedycol(vm, C, chrnum, n, matriz_f)
            if vmax2 is not None and cmax2 < chrnum:
                chrnum = cmax2
                col = list(C)
                vm = vmax2 - 1
            else:
                vm -= 1
        else:
            vm -= 1

    return chrnum, tuple(col)
