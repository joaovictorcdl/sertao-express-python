class No:
    def __init__ (self, dado):
        self.dado = dado
        self.proximo = None

class Fila:
    def __init__ (self):
        self.cabeca = None
        self.cauda = None

    def entrar_na_fila(self, valor):
        novo_no = No(valor)

        if self.cabeca is None:
            self.cabeca = novo_no
            self.cauda = novo_no
            return

        self.cauda.proximo = novo_no
        self.cauda = novo_no

    def sair_da_fila(self):
        if self.cabeca is None:
            return

        elemento_que_saiu = self.cabeca.dado
        self.cabeca = self.cabeca.proximo

        if self.cabeca is None:
            self.cauda = None

        return elemento_que_saiu

    def fila_esta_vazia(self):
        if self.cabeca is None:
            return True
        else:
            return False