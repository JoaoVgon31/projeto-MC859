from pli_callback import decodificar_cor, encontrar_violacoes


def test_decodificar_cor_retorna_indice_ativo():
    assert decodificar_cor([0.0, 1.0, 0.0]) == 2
    assert decodificar_cor([1.0, 0.0, 0.0]) == 1


def test_decodificar_cor_aceita_valores_quase_binarios():
    assert decodificar_cor([0.001, 0.999, 0.0]) == 2


def test_encontra_violacao_simples():
    matriz = [
        [0, 3, 0],
        [3, 0, 0],
        [0, 0, 0],
    ]
    cores = {0: 1, 1: 2, 2: 1}

    violacoes = encontrar_violacoes(cores, matriz)

    assert violacoes == [(0, 1, 1, 2)]


def test_sem_violacoes_quando_distancia_suficiente():
    matriz = [
        [0, 3],
        [3, 0],
    ]
    cores = {0: 1, 1: 4}

    assert encontrar_violacoes(cores, matriz) == []


def test_ignora_pares_sem_incompatibilidade():
    matriz = [
        [0, 0],
        [0, 0],
    ]
    cores = {0: 1, 1: 1}

    assert encontrar_violacoes(cores, matriz) == []
