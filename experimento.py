import time

from forca_bruta import resolver_forca_bruta
from gerador_instancias import gerar_grafo_fuzzy
from pli import resolver_coloracao_df

# from visualizador import plotar_grafo


def executar_experimentos():
    tipo_instancia = 2

    print("=== PARTE 1: VALIDAÇÃO (Instância Pequena) ===")
    n_val = 5
    matriz_val = gerar_grafo_fuzzy(n_val, tipo_instancia)

    print(f"Resolvendo grafo de {n_val} nós por Força Bruta...")
    k_fb, cores_fb = resolver_forca_bruta(matriz_val)
    print(f"Resultado Força Bruta -> K ótimo: {k_fb}, Cores: {cores_fb}")

    print(f"\nResolvendo o grafo de {n_val} nós com Gurobi (PLI)...")
    cores_pli_val = resolver_coloracao_df(matriz_val, tempo_limite=900)
    print(f"Resultado PLI -> Cores: {cores_pli_val}")

    print("\n" + "=" * 50 + "\n")

    print("=== PARTE 2: RESULTADOS COMPUTACIONAIS E GARGALOS ===")
    tamanhos = [35]

    for n in tamanhos:
        print(f"\n--- Instância de {n} nós (Tipo {tipo_instancia}) ---")
        matriz_exp = gerar_grafo_fuzzy(n, tipo_instancia)

        print("Iniciando Gurobi (Limite: 15 min)...")
        cores_finais = resolver_coloracao_df(matriz_exp, tempo_limite=900)

        if cores_finais:
            print(f"Atribuição final de cores: {cores_finais}")
            # plotar_grafo(matriz_exp, cores_finais, f"gurobi_experimento_{n}_nos.png")

        time.sleep(1)


if __name__ == "__main__":
    executar_experimentos()
