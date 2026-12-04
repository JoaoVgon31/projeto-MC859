from forca_bruta import resolver_forca_bruta
from gerador_instancias import gerar_grafo_fuzzy
from pli import resolver_coloracao_df
from pli_callback import resolver_coloracao_df_callback


def test_callback_encontra_mesmo_otimo_que_forca_bruta_e_bigm():
    matriz = gerar_grafo_fuzzy(5, 2, seed=42)

    k_otimo, _ = resolver_forca_bruta(matriz)
    cores_bigm = resolver_coloracao_df(matriz, tempo_limite=60)
    cores_callback = resolver_coloracao_df_callback(matriz, tempo_limite=60)

    assert k_otimo is not None
    assert cores_bigm is not None
    assert cores_callback is not None
    assert max(cores_bigm.values()) == k_otimo
    assert max(cores_callback.values()) == k_otimo
