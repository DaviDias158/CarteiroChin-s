# Trabalho Prático 3

Este projeto implementa a solução para o Problema do Carteiro Chinês (PCC) em um dígrafo ponderado, utilizando a eulerização manual seguida pela aplicação do **Algoritmo de Hierholzer** para encontrar o circuito euleriano de custo mínimo.

# Resolução de Problemas com Grafos
Orientador: Prof. Me Ricardo Carubbi

Alunos: Davi Dias, João Pedro Brasil, Lucas Lustosa

Link do video: [Trabalho Prático 3 no Youtube](https://youtu.be/EjRSL9hgfgI)

---

## Descrição da Eulerização

Para que um dígrafo admita um circuito euleriano, ele precisa ser balanceado, ou seja, para cada vértice $v$, o grau de entrada deve ser igual ao grau de saída: $d_{in}(v) = d_{out}(v)$.

### Análise do Grafo Original
No grafo da Figura 1 do trabalho, identificamos os seguintes vértices desbalanceados:
* **Vértice a (0):** $d_{in}=1, d_{out}=2$ (Déficit de entrada: -1)
* **Vértice b (1):** $d_{in}=1, d_{out}=2$ (Déficit de entrada: -1)
* **Vértice e (4):** $d_{in}=3, d_{out}=2$ (Excesso de entrada: +1)
* **Vértice f (5):** $d_{in}=2, d_{out}=1$ (Excesso de entrada: +1)

### Estratégia de Ajuste (Eulerização Manual)
Para balancear o grafo, foram adicionadas arestas (duplicando caminhos existentes) para levar o "fluxo" dos vértices com excesso para os com déficit pelo menor custo possível:
1.  **De e para a:** Adicionada a aresta `4 -> 0` (Custo: 12).
2.  **De f para b:** Adicionado o caminho mais curto `5 -> 2 -> 3 -> 4 -> 0 -> 1` (Custo total: $22 + 20 + 5 + 12 + 10 = 69$).

**Custo total da eulerização:** $12 + 69 = 81$.  
Somado ao custo original das arestas ($195$), o circuito final resulta em um custo total de **276.00**.

---

## Estrutura do Projeto

* `dados/`: Contém os arquivos de texto com a estrutura do grafo.
    * `entrada_original.txt`: Instância original do problema.
    * `entrada_eulerizada.txt`: Instância após a adição manual de arestas.
* `src/`:
    * `main.py`: Ponto de entrada que coordena a leitura, verificação de graus e execução do algoritmo.
    * `DirectedEulerianCycle.py`: Implementação do Algoritmo de Hierholzer.
    * `edge_weighted_digraph.py`: Representação do grafo com pesos.
    * `directed_edge.py`: Representação das arestas direcionadas.
    * `digraph.py`: Classe base para grafos direcionados.

---

## Como Executar

Certifique-se de ter o Python 3 instalado em sua máquina.

1. Navegue até a pasta raiz do projeto no terminal.
2. Execute o seguinte comando:

```bash
python src/main.py dados/entrada_eulerizada.txt
