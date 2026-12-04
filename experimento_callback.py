import time

from forca_bruta import resolver_forca_bruta
from gerador_instancias import gerar_grafo_fuzzy
from pli import resolver_coloracao_df
from pli_callback import resolver_coloracao_df_callback


def executar_experimentos():
    tipo_instancia = 2

    print("=== PARTE 1: VALIDAÇÃO (Instância Pequena) ===")
    n_val = 5
    matriz_val = gerar_grafo_fuzzy(n_val, tipo_instancia)

    print(f"Resolvendo grafo de {n_val} nós por Força Bruta...")
    k_fb, cores_fb = resolver_forca_bruta(matriz_val)
    print(f"Resultado Força Bruta -> K ótimo: {k_fb}, Cores: {cores_fb}")

    print(f"\nResolvendo o grafo de {n_val} nós com Gurobi (PLI, Big-M v1)...")
    cores_bigm_val = resolver_coloracao_df(matriz_val, tempo_limite=900)
    print(f"Resultado PLI Big-M -> Cores: {cores_bigm_val}")

    print(f"\nResolvendo o grafo de {n_val} nós com Gurobi (PLI, callback v3)...")
    cores_callback_val = resolver_coloracao_df_callback(matriz_val, tempo_limite=900)
    print(f"Resultado PLI Callback -> Cores: {cores_callback_val}")

    print("\n" + "=" * 50 + "\n")

    print("=== PARTE 2: COMPARAÇÃO DE PERFORMANCE (Big-M v1 vs Callback v3) ===")
    tamanhos = [35]

    for n in tamanhos:
        print(f"\n--- Instância de {n} nós (Tipo {tipo_instancia}) ---")
        matriz_exp = gerar_grafo_fuzzy(n, tipo_instancia)

        print("Iniciando Gurobi Big-M (v1, limite: 15 min)...")
        cores_bigm = resolver_coloracao_df(matriz_exp, tempo_limite=900)
        if cores_bigm:
            print(f"Atribuição final (Big-M): {cores_bigm}")

        print("\nIniciando Gurobi Callback (v3, limite: 15 min)...")
        cores_callback = resolver_coloracao_df_callback(matriz_exp, tempo_limite=900)
        if cores_callback:
            print(f"Atribuição final (Callback): {cores_callback}")

        time.sleep(1)


if __name__ == "__main__":
    executar_experimentos()
