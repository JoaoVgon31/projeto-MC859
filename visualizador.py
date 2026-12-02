import matplotlib.pyplot as plt
import networkx as nx
from matplotlib import cm


def plotar_grafo(matriz_f, cores_finais, nome_arquivo="grafo_colorido.png"):
    """
    Gera e salva uma visualização do grafo colorido com IDs e valores das cores.
    """
    # Garante que o nome do ficheiro é uma string e termina com a extensão correta
    nome_arquivo = str(nome_arquivo)
    if not nome_arquivo.endswith(".png"):
        nome_arquivo += ".png"

    n = len(matriz_f)
    G = nx.Graph()

    # Adiciona os nós
    for i in range(n):
        G.add_node(i)

    # Adiciona as arestas apenas onde há incompatibilidade (f_ij > 0)
    for i in range(n):
        for j in range(i + 1, n):
            f_ij = matriz_f[i][j]
            if f_ij > 0:
                G.add_edge(i, j, weight=f_ij)

    # Extrai os valores numéricos das cores atribuídas
    valores_cores = [cores_finais[i] for i in range(n)]
    cor_maxima = max(valores_cores) if valores_cores else 1

    # Define o layout (a forma como os nós se espalham na tela)
    pos = nx.spring_layout(G, seed=42)

    plt.figure(figsize=(10, 8))

    # Desenha os nós com escala fixa para a paleta de cores
    nx.draw_networkx_nodes(
        G,
        pos,
        node_size=1200,
        node_color=valores_cores,
        cmap=cm.tab20,
        vmin=1,
        vmax=cor_maxima,
        edgecolors="black",
    )

    # Cria e desenha os rótulos
    rotulos_nos = {i: f"Cor {cores_finais[i]}" for i in range(n)}
    nx.draw_networkx_labels(
        G, pos, labels=rotulos_nos, font_size=9, font_color="black", font_weight="bold"
    )

    # Desenha as arestas
    nx.draw_networkx_edges(G, pos, alpha=0.5)

    # Desenha os rótulos das arestas mostrando a distância f_ij exigida
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=9)

    plt.title(f"Coloração (d,f) - Grafo de {n} nós\nMáxima cor utilizada: {cor_maxima}")
    plt.axis("off")

    # Salva a imagem com tratamento contra erros de tipo de variável
    plt.savefig(nome_arquivo, format="PNG", dpi=300, bbox_inches="tight")
    print(f"Grafo salvo como {nome_arquivo}")
    plt.close()
