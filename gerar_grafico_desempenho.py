"""
Gera o gráfico de desempenho (tempo de execução vs. n) usado no relatório
final, comparando v1 (Big-M), v2 (heurística + Big-M por restrição), v3
(sem Big-M, corte par-a-par), v4 (sem Big-M, corte estrela) e o
backtracking exato do artigo (Muñoz et al., 2005).

Dados retirados dos resumos já versionados em resultados/ (mesma seed por
tamanho: seed = 42 + n, tipo de instância 2 — ver resultados/seeds.json).
Pontos marcados como "timeout" não atingiram prova de otimalidade dentro do
limite de 900s (o valor plotado é o tempo limite, não o tempo de solução).
"""

import matplotlib.pyplot as plt

CORES = {
    "v1": "#2a78d6",
    "v2": "#eb6834",
    "v3": "#1baf7a",
    "v4": "#eda100",
    "bt": "#e87ba4",
}
MARCADORES = {"v1": "o", "v2": "s", "v3": "^", "v4": "P", "bt": "D"}
ROTULOS = {
    "v1": "v1 — Big-M",
    "v2": "v2 — heurística + Big-M por restrição",
    "v3": "v3 — sem Big-M (corte par-a-par)",
    "v4": "v4 — sem Big-M (corte estrela)",
    "bt": "backtracking exato (artigo)",
}

# n -> (tempo_s, estourou_tempo_limite)
DADOS = {
    "v1": {
        5: (0.00, False), 6: (0.00, False), 7: (0.00, False), 10: (0.01, False),
        15: (0.22, False), 20: (1.11, False), 25: (2.19, False), 30: (57.37, False),
        35: (900.0, True), 40: (900.0, True),
    },
    "v2": {
        5: (0.00, False), 6: (0.00, False), 7: (0.00, False), 10: (0.00, False),
        15: (0.09, False), 20: (0.77, False), 25: (1.48, False), 30: (334.84, False),
        35: (900.0, True), 40: (900.0, True),
    },
    "v3": {
        5: (0.02, False), 6: (0.04, False), 7: (0.07, False), 10: (0.16, False),
        15: (4.79, False), 20: (17.76, False), 25: (42.74, False), 30: (900.0, True),
        35: (900.0, True), 40: (900.0, True),
    },
    "v4": {
        5: (0.63, False), 6: (0.02, False), 7: (0.05, False), 10: (0.25, False),
        15: (1.35, False), 20: (15.45, False), 25: (14.7, False), 30: (514.18, False),
        35: (900.0, True), 40: (900.01, True),
    },
    "bt": {
        5: (0.09, False), 6: (0.09, False), 7: (0.09, False), 10: (0.09, False),
        15: (26.92, False), 20: (284.45, False), 25: (900.0, True),
    },
}

PISO_LOG = 0.005  # tempos de 0.00s são arredondamento; piso só para a escala log


def plotar():
    fig, ax = plt.subplots(figsize=(7, 4.2))

    for serie, pontos in DADOS.items():
        ns = sorted(pontos)
        tempos = [max(pontos[n][0], PISO_LOG) for n in ns]
        estourou = [pontos[n][1] for n in ns]

        ax.plot(ns, tempos, color=CORES[serie], linewidth=2, zorder=2,
                label=ROTULOS[serie])

        ns_ok = [n for n, e in zip(ns, estourou) if not e]
        t_ok = [t for t, e in zip(tempos, estourou) if not e]
        ax.scatter(ns_ok, t_ok, color=CORES[serie], marker=MARCADORES[serie],
                    s=45, zorder=3, edgecolors="white", linewidths=0.6)

        ns_to = [n for n, e in zip(ns, estourou) if e]
        t_to = [t for t, e in zip(tempos, estourou) if e]
        if ns_to:
            ax.scatter(ns_to, t_to, facecolors="white", edgecolors=CORES[serie],
                       marker=MARCADORES[serie], s=45, zorder=3, linewidths=1.4)

    ax.set_yscale("log")
    ax.set_xlabel("n (número de vértices)")
    ax.set_ylabel("tempo de execução (s, escala log)")
    ax.axhline(900, color="#898781", linewidth=1, linestyle=":", zorder=1)
    ax.text(5, 900, "limite de 15 min (900s)", color="#52514e", fontsize=8,
            va="bottom")
    ax.grid(True, which="both", color="#e1e0d9", linewidth=0.6, zorder=0)
    ax.set_axisbelow(True)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)

    ax.legend(loc="lower right", fontsize=8, frameon=False)
    ax.set_title(
        "Tempo de execução vs. tamanho da instância\n"
        "(marcador vazado = não provou otimalidade em 900s)",
        fontsize=10,
    )

    fig.tight_layout()
    fig.savefig("resultados/figura_desempenho.png", dpi=200)
    print("Figura salva em resultados/figura_desempenho.png")


if __name__ == "__main__":
    plotar()
