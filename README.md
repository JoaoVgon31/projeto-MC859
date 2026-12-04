# Coloração (d, f)-estendida — MC859

Implementação e experimentos computacionais para o problema de coloração
(d, f)-estendida de grafos, resolvido via Programação Linear Inteira (PLI)
com Gurobi e, para instâncias pequenas, via força bruta para validação.

A modelagem matemática completa está em
`Modelagem PLI - Coloração (d, f)-estendida.pdf` (fonte em `.tex`).

## Estrutura do projeto

- `gerador_instancias.py` — gera instâncias (matrizes de incompatibilidade fuzzy)
  a partir de distribuições de probabilidade (tipos 1, 2 e 3).
- `forca_bruta.py` — resolve instâncias pequenas por busca exaustiva, usado
  para validar o modelo PLI.
- `heuristica_gulosa.py` — computa um limite superior por coloração gulosa,
  usado para apertar os limites de variáveis e Big-M por restrição no PLI.
- `backtracking.py` — algoritmo exato de backtracking (baseado em Brown)
  descrito em Muñoz et al. (2005), seção 3.3, usado como segundo método
  exato de referência (mais escalável que `forca_bruta.py`, porém ainda
  exponencial).
- `pli.py` — modelo de PLI (Gurobi) que resolve a coloração (d, f)-estendida.
- `visualizador.py` — plota o grafo colorido resultante em um `.png`.
- `experimento.py` — script principal que roda a validação (força bruta vs.
  PLI) e os experimentos computacionais para instâncias maiores.
- `experimento_backtracking.py` — roda `backtracking.py` em instâncias de
  tamanho crescente (mesma lista de tamanhos usada em
  `resultados/v1-baseline-bigM/`), com limite de 15 minutos por instância,
  parando no primeiro tamanho que estourar o limite.
- `resultados/` — resultados arquivados de rodadas específicas (milestones),
  versionados no repositório: logs do Gurobi (`v1-baseline-bigM/`) e CSVs de
  tempo/número cromático por tamanho (`v1-backtracking/`).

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
