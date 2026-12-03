import gurobipy as gp
from gurobipy import GRB

from heuristica_gulosa import colorir_guloso


def resolver_coloracao_df(matriz_f, tempo_limite=900):
    n = len(matriz_f)
    _, limite_cores = colorir_guloso(matriz_f)

    modelo = gp.Model("Coloracao_df_MC859")
    modelo.setParam("LogFile", f"gurobi_experimento_{n}_nos.log")
    modelo.setParam("TimeLimit", tempo_limite)

    # Variáveis de decisão
    # c[i]: cor do nó i (1 a n)
    c = modelo.addVars(n, vtype=GRB.INTEGER, lb=1, ub=limite_cores, name="c")

    # w: variável auxiliar para a maior cor (equivalente ao max_cor)
    w = modelo.addVar(vtype=GRB.INTEGER, lb=1, ub=limite_cores, name="w")

    # y[i,j]: variável binária para a restrição disjuntiva (Big-M)
    y = modelo.addVars(n, n, vtype=GRB.BINARY, name="y")

    # Função Objetivo: Minimizar a maior cor (w)
    modelo.setObjective(w, GRB.MINIMIZE)

    # Restrições
    for i in range(n):
        # 1. Definição do limite superior w >= c_i
        modelo.addConstr(w >= c[i], name=f"limite_w_{i}")

        for j in range(i + 1, n):
            f_ij = matriz_f[i][j]
            if f_ij > 0:  # Apenas cria restrições se houver incompatibilidade
                # M por restrição: menor valor que ainda anula a restrição
                # relaxada, dado o limite de cores em uso (ver spec).
                M_ij = f_ij + limite_cores - 1

                # 2. Linearização do Módulo |c_i - c_j| >= f_ij
                # c_i - c_j >= f_ij - M_ij * (1 - y_ij)
                modelo.addConstr(
                    c[i] - c[j] >= f_ij - M_ij * (1 - y[i, j]), name=f"dist_pos_{i}_{j}"
                )

                # c_j - c_i >= f_ij - M_ij * y_ij
                modelo.addConstr(
                    c[j] - c[i] >= f_ij - M_ij * y[i, j], name=f"dist_neg_{i}_{j}"
                )

    modelo.optimize()

    # Extração de resultados
    if modelo.status in [GRB.OPTIMAL, GRB.TIME_LIMIT]:
        print(f"\nTempo de Execução: {modelo.Runtime:.2f} segundos")
        print(f"Melhor Limitante Superior (Solução Viável Encontrada): {modelo.ObjVal}")
        print(f"Melhor Limitante Inferior: {modelo.ObjBound}")
        print(f"Gap de Otimalidade: {modelo.MIPGap * 100:.2f}%")

        cores_finais = {i: int(c[i].X) for i in range(n)}
        return cores_finais
    else:
        print("Solução não encontrada no tempo limite ou modelo inviável.")
        return None
