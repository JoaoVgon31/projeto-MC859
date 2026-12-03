from heuristica_gulosa import colorir_guloso


def test_colorir_guloso_respeita_restricoes_df():
    matriz = [
        [0, 3, 1, 0],
        [3, 0, 2, 1],
        [1, 2, 0, 3],
        [0, 1, 3, 0],
    ]

    cores, limite_heuristico = colorir_guloso(matriz)

    assert len(cores) == 4
    assert limite_heuristico == max(cores.values())
    for i in range(4):
        for j in range(4):
            f_ij = matriz[i][j]
            if f_ij > 0:
                assert abs(cores[i] - cores[j]) >= f_ij


def test_colorir_guloso_cores_comecam_em_1():
    matriz = [[0, 1], [1, 0]]

    cores, limite_heuristico = colorir_guloso(matriz)

    assert min(cores.values()) >= 1
    assert limite_heuristico >= 1
