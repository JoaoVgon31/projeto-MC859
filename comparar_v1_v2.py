import os
import re
import subprocess
import time
import types

import numpy as np

from gerador_instancias import gerar_grafo_fuzzy
from pli import resolver_coloracao_df as resolver_v2

SEED = 42
TIPO_INSTANCIA = 2
TAMANHOS = [5, 6, 7, 10, 15, 20, 25, 30, 35, 40, 50, 75]
TAG_V1 = "v1-baseline-bigM"
DIR_SAIDA = "resultados/comparativo-v1-v2"


def carregar_resolver_v1():
    codigo_v1 = subprocess.run(
        ["git", "show", f"{TAG_V1}:pli.py"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout

    modulo_v1 = types.ModuleType("pli_v1_bigm")
    exec(compile(codigo_v1, f"pli.py@{TAG_V1}", "exec"), modulo_v1.__dict__)
    return modulo_v1.resolver_coloracao_df


def extrair_metricas(caminho_log):
    with open(caminho_log) as arquivo:
        conteudo = arquivo.read()

    match_resultado = re.search(
        r"Best objective ([0-9.eE+-]+), best bound ([0-9.eE+-]+), gap ([0-9.]+)%",
        conteudo,
    )
    match_tempo = re.search(r"in ([0-9.]+) seconds", conteudo)

    return {
        "objetivo": float(match_resultado.group(1)) if match_resultado else None,
        "bound": float(match_resultado.group(2)) if match_resultado else None,
        "gap_pct": float(match_resultado.group(3)) if match_resultado else None,
        "tempo_s": float(match_tempo.group(1)) if match_tempo else None,
    }


def rodar_uma_versao(resolver, matriz, n, versao):
    nome_log_padrao = f"gurobi_experimento_{n}_nos.log"
    if os.path.exists(nome_log_padrao):
        os.remove(nome_log_padrao)

    inicio = time.time()
    resolver(matriz, tempo_limite=900)
    duracao_wall = time.time() - inicio

    os.makedirs(f"{DIR_SAIDA}/logs", exist_ok=True)
    nome_log_arquivado = f"{DIR_SAIDA}/logs/{n}_nos_{versao}.log"
    os.replace(nome_log_padrao, nome_log_arquivado)

    metricas = extrair_metricas(nome_log_arquivado)
    metricas["duracao_wall_s"] = duracao_wall
    return metricas


def executar_comparacao():
    resolver_v1 = carregar_resolver_v1()
    os.makedirs(DIR_SAIDA, exist_ok=True)

    linhas_resumo = [
        "| n | obj v1 | gap v1 | t v1 (s) | obj v2 | gap v2 | t v2 (s) | mesmo ótimo? |",
        "|---|---|---|---|---|---|---|---|",
    ]

    for n in TAMANHOS:
        np.random.seed(SEED + n)
        matriz = gerar_grafo_fuzzy(n, TIPO_INSTANCIA)

        print(f"\n=== n={n} nós (seed={SEED + n}) ===")

        print(f"Rodando v1 ({TAG_V1}) ...")
        metricas_v1 = rodar_uma_versao(resolver_v1, matriz, n, "v1")
        print(f"  v1 -> obj={metricas_v1['objetivo']} gap={metricas_v1['gap_pct']}% tempo={metricas_v1['tempo_s']}s")

        print("Rodando v2 (atual) ...")
        metricas_v2 = rodar_uma_versao(resolver_v2, matriz, n, "v2")
        print(f"  v2 -> obj={metricas_v2['objetivo']} gap={metricas_v2['gap_pct']}% tempo={metricas_v2['tempo_s']}s")

        mesmo_otimo = metricas_v1["objetivo"] == metricas_v2["objetivo"]
        if not mesmo_otimo:
            print(
                f"  AVISO: objetivos diferentes para n={n} "
                f"(v1={metricas_v1['objetivo']}, v2={metricas_v2['objetivo']})"
            )

        linhas_resumo.append(
            f"| {n} | {metricas_v1['objetivo']} | {metricas_v1['gap_pct']}% | "
            f"{metricas_v1['tempo_s']} | {metricas_v2['objetivo']} | {metricas_v2['gap_pct']}% | "
            f"{metricas_v2['tempo_s']} | {'sim' if mesmo_otimo else 'NÃO'} |"
        )

        with open(f"{DIR_SAIDA}/resumo.md", "w") as arquivo_resumo:
            arquivo_resumo.write(f"# Comparação v1 x v2 (seed={SEED}, tipo={TIPO_INSTANCIA})\n\n")
            arquivo_resumo.write("\n".join(linhas_resumo) + "\n")

    print("\nComparação completa. Resumo em", f"{DIR_SAIDA}/resumo.md")


if __name__ == "__main__":
    executar_comparacao()
