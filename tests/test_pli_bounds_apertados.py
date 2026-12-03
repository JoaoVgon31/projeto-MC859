import numpy as np

from forca_bruta import resolver_forca_bruta
from gerador_instancias import gerar_grafo_fuzzy
from pli import resolver_coloracao_df


def test_pli_encontra_mesmo_otimo_da_forca_bruta():
    np.random.seed(42)
    matriz = gerar_grafo_fuzzy(5, 2)

    k_otimo, _ = resolver_forca_bruta(matriz)
    cores_pli = resolver_coloracao_df(matriz, tempo_limite=60)

    assert k_otimo is not None
    assert cores_pli is not None
    assert max(cores_pli.values()) == k_otimo
