import csv
import multiprocessing
import os
import time

from backtracking import resolver_backtracking
from gerador_instancias import gerar_grafo_fuzzy

TAMANHOS = [5, 6, 7, 10, 15, 20, 25, 30, 35, 40, 50, 75]
TIPO_INSTANCIA = 2
TEMPO_LIMITE_SEGUNDOS = 900
DIR_RESULTADOS = os.path.join("resultados", "v1-backtracking")
ARQUIVO_RESULTADOS = os.path.join(DIR_RESULTADOS, "resultados_backtracking.csv")


def _worker(matriz, fila):
    chrnum, coloracao = resolver_backtracking(matriz)
    fila.put((chrnum, coloracao))


def rodar_com_timeout(matriz, tempo_limite):
    fila = multiprocessing.Queue()
    processo = multiprocessing.Process(target=_worker, args=(matriz, fila))

    inicio = time.perf_counter()
    processo.start()
    processo.join(timeout=tempo_limite)
    tempo_decorrido = time.perf_counter() - inicio

    if processo.is_alive():
        processo.terminate()
        processo.join()
        return None, None, tempo_decorrido, True

    chrnum, coloracao = fila.get()
    return chrnum, coloracao, tempo_decorrido, False


def executar_experimentos():
    os.makedirs(DIR_RESULTADOS, exist_ok=True)
    resultados = []

    for n in TAMANHOS:
        seed = 42 + n  # mesmo esquema de seed usado no rerun da v1 (bigM)
        matriz = gerar_grafo_fuzzy(n, TIPO_INSTANCIA, seed=seed)

        print(f"--- n={n} (tipo {TIPO_INSTANCIA}, seed={seed}) ---")
        chrnum, _coloracao, tempo_decorrido, estourou_tempo = rodar_com_timeout(
            matriz, TEMPO_LIMITE_SEGUNDOS
        )

        if estourou_tempo:
            print(f"Estourou o limite de {TEMPO_LIMITE_SEGUNDOS}s. Parando aqui.")
        else:
            print(f"chrnum={chrnum}, tempo={tempo_decorrido:.2f}s")

        resultados.append(
            {
                "n": n,
                "tipo": TIPO_INSTANCIA,
                "seed": seed,
                "chrnum": chrnum,
                "tempo_segundos": round(tempo_decorrido, 4),
                "estourou_tempo": estourou_tempo,
            }
        )

        if estourou_tempo:
            break

    with open(ARQUIVO_RESULTADOS, "w", newline="") as f:
        campos = ["n", "tipo", "seed", "chrnum", "tempo_segundos", "estourou_tempo"]
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(resultados)

    print(f"\nResultados salvos em {ARQUIVO_RESULTADOS}")


if __name__ == "__main__":
    executar_experimentos()
