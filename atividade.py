class Livro:
    def __init__(self, titulo, autor, exemplares_disponiveis):
        self.titulo = titulo
        self.autor = autor
        self._exemplares_disponiveis = exemplares_disponiveis 

    @property
    def exemplares_disponiveis(self):
        return self._exemplares_disponiveis

    @exemplares_disponiveis.setter
    def exemplares_disponiveis(self, valor):
        if valor < 0:
            print("Erro: A quantidade de exemplares não pode ser negativa.")
        else:
            self._exemplares_disponiveis = valor

    def informacoes(self):
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Exemplares disponíveis: {self.exemplares_disponiveis}")

    def emprestar(self, qtd):
        if qtd <= 0:
            print("Erro: A quantidade para empréstimo deve ser positiva.")
        elif qtd > self.exemplares_disponiveis:
            print("Erro: Não há exemplares suficientes para o empréstimo.")
        else:
            self.exemplares_disponiveis -= qtd
            print(f"{qtd} exemplar(es) emprestado(s) com sucesso.")

    def devolver(self, qtd):
        if qtd <= 0:
            print("Erro: A quantidade para devolução deve ser positiva.")
        else:
            self.exemplares_disponiveis += qtd
            print(f"{qtd} exemplar(es) devolvido(s) com sucesso.")
