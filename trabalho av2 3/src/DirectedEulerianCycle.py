## classe adaptada do EdgeWeightedDigraph

class DirectedEulerianCycle:
    def __init__(self, G):
        self.cycle = []
        self.total_cost = 0.0
        
        # 1. Calcula graus de entrada e saída
        in_degree = [0] * G.V
        out_degree = [0] * G.V
        
        for v in range(G.V):
            for e in G.adj[v]:
                out_degree[v] += 1
                in_degree[e.To()] += 1
                
        # Verifica se é balanceado (condição de Euler)
        self.is_balanced = all(in_degree[v] == out_degree[v] for v in range(G.V))
        if not self.is_balanced:
            return
            
        # Pega um vértice inicial que tenha arestas (para grafos com vértices isolados)
        start = 0
        for v in range(G.V):
            if out_degree[v] > 0:
                start = v
                break
                
        # 2. Executa Algoritmo de Hierholzer
        # Transforma o Bag de arestas em listas mutáveis para podermos fazer pop()
        adj_lists = [list(G.adj[v]) for v in range(G.V)]
        
        stack = [start]
        edge_stack = []      # Controla as arestas percorridas para somar o peso no final
        path_vertices = []
        path_edges_used = []

        while stack:
            v = stack[-1]
            if adj_lists[v]:
                e = adj_lists[v].pop()
                stack.append(e.To())
                edge_stack.append(e)
            else:
                path_vertices.append(stack.pop())
                if edge_stack:
                    path_edges_used.append(edge_stack.pop())

        # O ciclo é construído de trás para frente no Hierholzer
        self.cycle = path_vertices[::-1]
        self.total_cost = sum(e.weight for e in path_edges_used)

    def has_eulerian_cycle(self):
        return self.is_balanced and len(self.cycle) > 0
    