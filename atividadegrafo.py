from fila import Fila

class Grafo:

    def __init__(self):
        self.lista_adjacencia = {}

    def adicionar_vertice(self, vertice):

        if vertice == "":
            print("Erro: nome do local vazio!")
            return

        if vertice not in self.lista_adjacencia:
            self.lista_adjacencia[vertice] = []
            print(f"Local '{vertice}' cadastrado com sucesso!")
        else:
            print(f"Local '{vertice}' já está cadastrado!")

    def adicionar_aresta(self, origem, destino):

        if origem not in self.lista_adjacencia:
            print(f"Erro: local '{origem}' não cadastrado!")
            return

        if destino not in self.lista_adjacencia:
            print(f"Erro: local '{destino}' não cadastrado!")
            return

        if origem == destino:
            print("Erro: um local não pode conectar com ele mesmo!")
            return

        if destino in self.lista_adjacencia[origem]:
            print("Erro: essa conexão já existe!")
            return

        if origem in self.lista_adjacencia[destino]:
            print("Erro: essa conexão já existe!")
            return

        self.lista_adjacencia[origem].append(destino)
        self.lista_adjacencia[destino].append(origem)

        print(f"Conexão entre '{origem}' e '{destino}' realizada com sucesso!")

    def remover_aresta(self, origem, destino):

        if origem not in self.lista_adjacencia or destino not in self.lista_adjacencia:
            print("Erro: local não encontrado!")
            return

        if destino not in self.lista_adjacencia[origem]:
            print("Erro: essa conexão não existe!")
            return

        self.lista_adjacencia[origem].remove(destino)
        self.lista_adjacencia[destino].remove(origem)

        print(f"Conexão entre '{origem}' e '{destino}' removida com sucesso!")

    def mostrar_grafo(self):

        print("\n========== REDE DE DISTRIBUIÇÃO ==========")

        if len(self.lista_adjacencia) == 0:
            print("Nenhum local cadastrado!")
            return

        for vertice in self.lista_adjacencia:
            print(f"{vertice} -> {self.lista_adjacencia[vertice]}")

        print("==========================================")

    def menor_rota_bfs(self, origem, destino):
        if origem not in self.lista_adjacencia:
            return False

        if destino not in self.lista_adjacencia:
            return False

        fila = Fila()
        visitados = []
        conexoes = []

        fila.entrar_na_fila(origem)
        visitados.append(origem)

        while not fila.fila_esta_vazia():
            atual = fila.sair_da_fila()

            if atual == destino:
                break

            for vizinho in self.lista_adjacencia[atual]:
                if vizinho not in visitados:
                    visitados.append(vizinho)
                    conexoes.append([atual, vizinho])
                    fila.entrar_na_fila(vizinho)

        if destino not in visitados:
            print("Rota inexistente.")
            return False

        caminho = [destino]
        atual = destino

        while atual != origem:

            encontrou = False

            for i in range(len(conexoes)):

                if conexoes[i][1] == atual:
                    atual = conexoes[i][0]
                    caminho.insert(0, atual)
                    encontrou = True
                    break

            if not encontrou:
                print("Não foi possível reconstruir a rota.")
                return False

        rota = ""

        for i in range(len(caminho)):
            rota += caminho[i]

            if i < len(caminho) - 1:
                rota += " -> "

        print("Menor rota:", rota)

        return caminho

    def explorar_rede_dfs(self, origem):
        if origem not in self.lista_adjacencia:
            print("Local não encontrado!")
            return

        visitados = []

        def dfs(atual):
            visitados.append(atual)
            print("Visitando:", atual)

            for vizinho in self.lista_adjacencia[atual]:
                if vizinho not in visitados:
                    print("Indo de", atual, "para", vizinho)
                    dfs(vizinho)

            if atual != origem:
                print(f"Beco sem saída em {atual} -> Voltando...")

        dfs(origem)

    
    def simular_bloqueio(self, origem_bloqueada, destino_bloqueado):
        print("\nSimulando bloqueio de rua...")

        self.remover_aresta(origem_bloqueada, destino_bloqueado)

