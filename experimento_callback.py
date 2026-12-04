import os
import re
import time

from gerador_instancias import gerar_grafo_fuzzy
from pli_callback import resolver_coloracao_df_callback

SEED_BASE = 42
TIPO_INSTANCIA = 2
TAMANHOS = [5, 6, 7, 10, 15, 20, 25, 30, 35, 40, 50, 75]
DIR_SAIDA = "resultados/v3-sem-bigm-callback"


def extrair_metricas(caminho_log):
    with open(caminho_log) as arquivo:
        conteudo = arquivo.read()

    match_resultado = re.search(
        r"Best objective ([0-9.eE+-]+), best bound ([0-9.eE+-]+), gap ([0-9.]+)%",
        conteudo,
    )
    match_tempo = re.search(r"in ([0-9.]+) seconds", conteudo)
    match_cortes = re.search(r"Número de lazy constraints geradas: (\d+)", conteudo)

    return {
        "objetivo": float(match_resultado.group(1)) if match_resultado else None,
        "bound": float(match_resultado.group(2)) if match_resultado else None,
        "gap_pct": float(match_resultado.group(3)) if match_resultado else None,
        "tempo_s": float(match_tempo.group(1)) if match_tempo else None,
        "lazy_constraints": int(match_cortes.group(1)) if match_cortes else None,
    }


def executar_experimentos():
    os.makedirs(f"{DIR_SAIDA}/logs", exist_ok=True)

    linhas_resumo = [
        "| n | seed | objetivo | gap (%) | tempo (s) | lazy constraints |",
        "|---|---|---|---|---|---|",
    ]

    for n in TAMANHOS:
        seed = SEED_BASE + n
        matriz = gerar_grafo_fuzzy(n, TIPO_INSTANCIA, seed=seed)

        print(f"\n=== n={n} nós (seed={seed}) ===")
        print("Iniciando Gurobi Callback (v3, limite: 15 min)...")

        nome_log_padrao = f"gurobi_callback_experimento_{n}_nos.log"
        if os.path.exists(nome_log_padrao):
            os.remove(nome_log_padrao)

        resolver_coloracao_df_callback(matriz, tempo_limite=900)

        nome_log_arquivado = f"{DIR_SAIDA}/logs/{n}_nos_v3.log"
        os.replace(nome_log_padrao, nome_log_arquivado)

        metricas = extrair_metricas(nome_log_arquivado)
        print(
            f"  v3 -> obj={metricas['objetivo']} gap={metricas['gap_pct']}% "
            f"tempo={metricas['tempo_s']}s cortes={metricas['lazy_constraints']}"
        )

        linhas_resumo.append(
            f"| {n} | {seed} | {metricas['objetivo']} | {metricas['gap_pct']} | "
            f"{metricas['tempo_s']} | {metricas['lazy_constraints']} |"
        )

        with open(f"{DIR_SAIDA}/resumo.md", "w") as arquivo_resumo:
            arquivo_resumo.write(
                f"# Resultados v3 (sem Big-M, via callback) — "
                f"seed_base={SEED_BASE}, tipo={TIPO_INSTANCIA}\n\n"
                "Mesmas seeds de `resultados/seeds.json` (branch v2): "
                "`seed = seed_base + n`. Comparável com "
                "`resultados/comparativo-v1-v2/logs/<n>_nos_v1.log` quando as "
                "branches forem integradas.\n\n"
            )
            arquivo_resumo.write("\n".join(linhas_resumo) + "\n")

        time.sleep(1)

    print("\nExperimento v3 completo. Resumo em", f"{DIR_SAIDA}/resumo.md")


if __name__ == "__main__":
    executar_experimentos()
