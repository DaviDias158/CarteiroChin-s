import sys

from EdgeWeightedDigraph import EdgeWeightedDigraph
from DirectedEulerianCycle import DirectedEulerianCycle

def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <caminho_para_arquivo.txt>")
        return

    # Mapeamento para exibir letras conforme a visualização da Figura 1
    letras = ['a', 'b', 'c', 'd', 'e', 'f']

    # Lê o dígrafo ponderado do arquivo (usando a classe base fornecida)
    with open(sys.argv[1], 'r') as f:
        G = EdgeWeightedDigraph(file=f)

    # Cálculo dos graus para relatório no console
    in_degree = [0] * G.V
    out_degree = [0] * G.V

    for v in range(G.V):
        for e in G.adj[v]:
            out_degree[v] += 1
            in_degree[e.To()] += 1

    print("--- Verificação de Balanceamento ---")
    is_balanced = True
    for v in range(G.V):
        nome = letras[v] if v < len(letras) else str(v)
        status = "Balanceado" if in_degree[v] == out_degree[v] else "DESBALANCEADO"
        if in_degree[v] != out_degree[v]:
            is_balanced = False
        print(f"Vértice {nome}: In = {in_degree[v]}, Out = {out_degree[v]} [{status}]")

    print(f"\nO grafo está balanceado? {'Sim' if is_balanced else 'Não'}")

    if not is_balanced:
        print("\nErro: O grafo não está eulerizado. Adicione as arestas necessárias.")
        return

    # Busca o circuito com Hierholzer
    eulerian = DirectedEulerianCycle(G)

    print("\n--- Circuito Euleriano Encontrado ---")
    if eulerian.has_eulerian_cycle():
        # Converte os índices numéricos de volta para letras para facilitar a leitura
        caminho_str = " -> ".join([letras[v] if v < len(letras) else str(v) for v in eulerian.cycle])
        print(caminho_str)
        print(f"\nCusto Total do Circuito (Soma dos Pesos): {eulerian.total_cost:.2f}")
    else:
        print("Nenhum circuito euleriano encontrado.")

if __name__ == "__main__":
    main()
