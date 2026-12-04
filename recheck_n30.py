import os
import time

import numpy as np

from comparar_v1_v2 import SEED, TIPO_INSTANCIA, carregar_resolver_v1, extrair_metricas
from gerador_instancias import gerar_grafo_fuzzy
from pli import resolver_coloracao_df as resolver_v2

N = 30
DIR_SAIDA = "resultados/comparativo-v1-v2/recheck-n30"


def rodar(resolver, matriz, versao):
    nome_log_padrao = f"gurobi_experimento_{N}_nos.log"
    if os.path.exists(nome_log_padrao):
        os.remove(nome_log_padrao)

    inicio = time.time()
    resolver(matriz, tempo_limite=900)
    duracao_wall = time.time() - inicio

    os.makedirs(DIR_SAIDA, exist_ok=True)
    nome_log_arquivado = f"{DIR_SAIDA}/{versao}.log"
    os.replace(nome_log_padrao, nome_log_arquivado)

    metricas = extrair_metricas(nome_log_arquivado)
    metricas["duracao_wall_s"] = duracao_wall
    return metricas


if __name__ == "__main__":
    resolver_v1 = carregar_resolver_v1()

    np.random.seed(SEED + N)
    matriz = gerar_grafo_fuzzy(N, TIPO_INSTANCIA)

    print("Recheck n=30 — máquina ociosa, mesma seed do run original")

    print("Rodando v1...")
    m_v1 = rodar(resolver_v1, matriz, "v1")
    print(f"  v1 -> obj={m_v1['objetivo']} gap={m_v1['gap_pct']}% tempo={m_v1['tempo_s']}s")

    print("Rodando v2...")
    m_v2 = rodar(resolver_v2, matriz, "v2")
    print(f"  v2 -> obj={m_v2['objetivo']} gap={m_v2['gap_pct']}% tempo={m_v2['tempo_s']}s")

    print("\nRecheck completo.")
