
from atividadegrafo import Grafo

grafo = Grafo()

locais = ["CD", "C", "A", "B", "D", "E",
          "H", "ES", "M", "F", "R", "O"]

for local in locais:
    grafo.adicionar_vertice(local)

arestas = [
    ("CD", "C"),
    ("C", "H"),
    ("CD", "A"),
    ("A", "F"),
    ("F", "H"),
    ("CD", "B"),
    ("B", "D"),
    ("D", "E"),
    ("E", "ES"),
    ("ES", "M"),
    ("M", "R"),
    ("R", "O"),
    ("O", "CD"),
    ("C", "B"),
    ("A", "B"),
    ("A", "E"),
    ("F", "ES"),
    ("H", "M"),
    ("R", "D"),
    ("O", "E")
]

for origem, destino in arestas:
    grafo.adicionar_aresta(origem, destino)

print("\nRota antes do bloqueio:")
grafo.menor_rota_bfs("CD", "H")

print("\nExplorando a rede com DFS:")
grafo.explorar_rede_dfs("CD")

grafo.simular_bloqueio("C", "H")

print("\nRota depois do bloqueio:")
grafo.menor_rota_bfs("CD", "H")


print("\nDFS depois do bloqueio:")
grafo.explorar_rede_dfs("CD")
