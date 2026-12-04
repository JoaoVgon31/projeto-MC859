# Coloração (d, f)-estendida — MC859

Implementação e experimentos computacionais para o problema de coloração
(d, f)-estendida de grafos, resolvido via Programação Linear Inteira (PLI)
com Gurobi, comparando quatro formulações/versões (Big-M global, heurística
+ Big-M por restrição, lazy constraints via callback com corte par-a-par, e
com corte estrela) contra dois métodos exatos de referência (força bruta e
backtracking) para instâncias pequenas.

A modelagem matemática está em dois documentos:
- `Modelagem PLI - Coloração (d, f)-estendida.pdf` (fonte em `.tex`) —
  formulação original com Big-M (v1/v2).
- `Modelagem PLI - Coloração (d, f)-estendida (sem Big-M).tex` — formulação
  via lazy constraints/callback (v3/v4); ainda sem PDF compilado.

## Estrutura do projeto

- `gerador_instancias.py` — gera instâncias (matrizes de incompatibilidade fuzzy)
  a partir de distribuições de probabilidade (tipos 1, 2 e 3).
- `forca_bruta.py` — resolve instâncias pequenas por busca exaustiva, usado
  para validar o modelo PLI.
- `heuristica_gulosa.py` — computa um limite superior por coloração gulosa,
  usado para apertar os limites de variáveis e Big-M por restrição no PLI
  (v2).
- `backtracking.py` — algoritmo exato de backtracking (baseado em Brown)
  descrito em Muñoz et al. (2005), seção 3.3, usado como segundo método
  exato de referência (mais escalável que `forca_bruta.py`, porém ainda
  exponencial).
- `pli.py` — modelo de PLI (Gurobi) com Big-M que resolve a coloração
  (d, f)-estendida (v1: Big-M global; v2: heurística gulosa + Big-M por
  restrição).
- `pli_callback.py` — modelo de PLI sem Big-M, via lazy constraints geradas
  por callback do Gurobi quando uma solução viola a distância exigida (v3:
  corte par-a-par; v4: corte estrela, proíbe toda a janela de cores
  conflitantes de uma vez).
- `visualizador.py` — plota o grafo colorido resultante em um `.png`.
- `experimento.py` — script principal que roda a validação (força bruta vs.
  PLI) e os experimentos computacionais para instâncias maiores (v1/v2,
  usando `pli.py`).
- `experimento_callback.py` — roda `pli_callback.py` (v3/v4) nos mesmos
  tamanhos e seeds de `resultados/seeds.json`, para comparação direta com
  v1/v2.
- `experimento_backtracking.py` — roda `backtracking.py` em instâncias de
  tamanho crescente (mesma lista de tamanhos usada em
  `resultados/v1-baseline-bigM/`), com limite de 15 minutos por instância,
  parando no primeiro tamanho que estourar o limite.
- `comparar_v1_v2.py` — roda v1 e v2 nos mesmos tamanhos e seeds fixas
  (`resultados/seeds.json`), carregando o `pli.py` da tag `v1-baseline-bigM`
  via `git show` para comparar lado a lado com a v2 atual.
- `gerar_grafico_desempenho.py` — gera `resultados/figura_desempenho.png`
  (tempo de execução vs. n, escala log) a partir dos tempos já registrados
  nos `resumo.md` de cada milestone, usado no relatório final.
- `resultados/` — resultados arquivados de cada milestone, versionados no
  repositório: `v1-baseline-bigM/`, `v2-heuristica-bigm-por-restricao/`,
  `v3-sem-bigm-callback/`, `v4-corte-estrela/`, `v1-backtracking/`
  (comparação com o backtracking exato), `comparativo-v1-v2/` (v1 vs. v2
  nos mesmos tamanhos/seeds de `v1-baseline-bigM/`), e `seeds.json` (seed
  fixa por tamanho, reaproveitada em todas as comparações acima).

## Testes

Os testes estão em `tests/` e são executados com:

```bash
pytest
```

## Requisitos

- Python 3.12 (ver `.python-version`, usado via [pyenv](https://github.com/pyenv/pyenv))
- Uma licença do Gurobi (ver seção abaixo)

## Instalação

```bash
pip install -r requirements.txt
```

## Licença do Gurobi

O `gurobipy` resolve o modelo de PLI usando o solver Gurobi, que exige uma
licença válida para instâncias além do tamanho de demonstração gratuita.

1. Crie uma conta e solicite uma **licença acadêmica gratuita** em
   https://www.gurobi.com/academia/academic-program-and-licenses/
2. Instale a licença localmente com o utilitário `grbgetkey` (instruções
   enviadas pela Gurobi junto com a chave), que grava um arquivo
   `gurobi.lic` em seu diretório padrão (ex.: `~/gurobi.lic`), ou aponte
   para ele via variável de ambiente:

   ```bash
   export GRB_LICENSE_FILE=/caminho/para/gurobi.lic
   ```

   **Nunca** adicione o arquivo `gurobi.lic` ao repositório (ele já está
   coberto pelo `.gitignore`).

## Como executar

```bash
python experimento.py
```

O script:
1. Gera uma instância pequena (5 nós), resolve por força bruta e por PLI, e
   compara os resultados (validação do modelo).
2. Gera e resolve instâncias maiores via PLI (configurável na lista
   `tamanhos` dentro de `experimento.py`), com limite de tempo de 15 minutos
   por instância.

Cada execução do PLI grava um log do Gurobi em
`gurobi_experimento_<n>_nos.log` e, se a plotagem estiver habilitada, uma
imagem `gurobi_experimento_<n>_nos.png` com o grafo colorido. Esses arquivos
são saídas reproduzíveis do experimento e não são versionados no repositório.

Para rodar o algoritmo exato de backtracking do artigo (independente da PLI):

```bash
python experimento_backtracking.py
```

O script gera uma instância por tamanho com `seed` fixa (reprodutível),
resolve via `resolver_backtracking` com limite de 15 minutos por instância, e
para no primeiro tamanho que estourar esse limite. Resultado salvo em
`resultados/v1-backtracking/resultados_backtracking.csv`.

Para rodar o modelo sem Big-M (via callback, v3/v4):

```bash
python experimento_callback.py
```

O script usa as mesmas seeds fixas de `resultados/seeds.json` (`seed = 42 +
n`) para gerar instâncias comparáveis com `experimento.py`/`comparar_v1_v2.py`,
e grava o log do Gurobi em `gurobi_callback_experimento_<n>_nos.log`.

Para comparar v1 e v2 diretamente nos mesmos tamanhos/seeds do baseline:

```bash
python comparar_v1_v2.py
```
