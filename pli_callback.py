import gurobipy as gp
from gurobipy import GRB


def decodificar_cor(xvals):
    for idx, val in enumerate(xvals):
        if val > 0.5:
            return idx + 1
    raise ValueError("Nenhuma cor ativa encontrada em xvals")


def encontrar_violacoes(cores, matriz_f):
    n = len(cores)
    violacoes = []
    for i in range(n):
        for j in range(i + 1, n):
            f_ij = matriz_f[i][j]
            if f_ij > 0 and abs(cores[i] - cores[j]) < f_ij:
                violacoes.append((i, cores[i], j, cores[j]))
    return violacoes


def janela_proibida(cor_i, f_ij, K):
    return [b for b in range(1, K + 1) if abs(cor_i - b) < f_ij]


def resolver_coloracao_df_callback(matriz_f, tempo_limite=900, k_max=None):
    n = len(matriz_f)
    K = k_max if k_max is not None else 1 + (n - 1) * 3

    modelo = gp.Model("Coloracao_df_MC859_callback")
    modelo.setParam("LogFile", f"gurobi_callback_experimento_{n}_nos.log")
    modelo.setParam("TimeLimit", tempo_limite)
    modelo.Params.LazyConstraints = 1

    # x[i, k]: 1 se o nó i recebe a cor k
    x = modelo.addVars(n, range(1, K + 1), vtype=GRB.BINARY, name="x")

    # w: variável auxiliar para a maior cor usada
    w = modelo.addVar(vtype=GRB.INTEGER, lb=1, ub=K, name="w")

    modelo.setObjective(w, GRB.MINIMIZE)

    for i in range(n):
        # Atribuição única de cor
        modelo.addConstr(
            gp.quicksum(x[i, k] for k in range(1, K + 1)) == 1,
            name=f"atribuicao_{i}",
        )
        # Limite superior: w >= cor do nó i
        modelo.addConstr(
            w >= gp.quicksum(k * x[i, k] for k in range(1, K + 1)),
            name=f"limite_w_{i}",
        )

    modelo._x = x
    modelo._n = n
    modelo._K = K
    modelo._f = matriz_f
    modelo._num_cortes = 0

    def callback(model, where):
        if where == GRB.Callback.MIPSOL:
            cores = {}
            for i in range(model._n):
                xvals = model.cbGetSolution(
                    [model._x[i, k] for k in range(1, model._K + 1)]
                )
                cores[i] = decodificar_cor(xvals)

            for i, cor_i, j, cor_j in encontrar_violacoes(cores, model._f):
                janela = janela_proibida(cor_i, model._f[i][j], model._K)
                model.cbLazy(
                    len(janela) * model._x[i, cor_i]
                    + gp.quicksum(model._x[j, b] for b in janela)
                    <= len(janela)
                )
                model._num_cortes += 1

    modelo.optimize(callback)

    if modelo.status in [GRB.OPTIMAL, GRB.TIME_LIMIT]:
        print(f"\nTempo de Execução: {modelo.Runtime:.2f} segundos")
        print(f"Melhor Limitante Superior (Solução Viável Encontrada): {modelo.ObjVal}")
        print(f"Melhor Limitante Inferior: {modelo.ObjBound}")
        print(f"Gap de Otimalidade: {modelo.MIPGap * 100:.2f}%")
        modelo.message(f"Número de lazy constraints geradas: {modelo._num_cortes}\n")

        cores_finais = {}
        for i in range(n):
            xvals = [x[i, k].X for k in range(1, K + 1)]
            cores_finais[i] = decodificar_cor(xvals)
        return cores_finais
    else:
        print("Solução não encontrada no tempo limite ou modelo inviável.")
        return None
