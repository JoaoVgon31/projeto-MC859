# Nota sobre a comparação v1 vs. v2 (n=35)

A execução com 35 nós neste diretório (`gurobi_experimento_35_nos.log`) não é uma comparação apples-to-apples com `../v1-baseline-bigM/gurobi_experimento_35_nos.log`, pois `experimento.py` não semeia o RNG do NumPy antes de chamar `gerador_instancias.gerar_grafo_fuzzy`. Como resultado, a instância gerada na v1 (446 arestas) é diferente da gerada na v2 (455 arestas), mesmo que ambas tenham n=35 nós.

Portanto, as diferenças nos números de objetivo e gap registrados (ex.: objetivo 20→19, gap 30.0%→21.1%) não podem ser atribuídas diretamente à mudança de código v2 (uso de heurística gulosa e Big-M por restrição) com base apenas nestes artefatos; a comparação está confundida pela variância das instâncias.

Os logs demonstram que a v2 funciona corretamente e eficientemente na sua própria instância. Uma comparação rigorosa antes/depois exigiria semear a geração de instâncias para garantir determinismo entre as execuções — isso foi feito posteriormente em `resultados/comparativo-v1-v2/` (seeds fixas em `resultados/seeds.json`), que é a comparação v1 vs. v2 válida a ser usada no relatório.
