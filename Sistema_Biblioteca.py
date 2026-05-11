# SISTEMA DE GERENCIAMENTO DE BIBLIOTECA - VERSÃO INTERATIVA
# Desenvolvido por: MS-prog-964

class ItemBiblioteca:
    def __init__(self, codigo, titulo, autor, ano):
        self.codigo = codigo 
        self.titulo = titulo 
        self.autor = autor
        self.ano = ano
        self.status = "Disponível"

    def emprestar(self):
        if self.status == "Disponível":
           self.status = "Emprestado" 
           return "Item emprestado com sucesso!"
        else:
            return "Não é possível emprestar, esse item já está emprestado"

    def devolver(self):
        if self.status == "Emprestado":
            self.status = "Disponível"
            return "Item devolvido e disponível novamente!"        
    
    def descrever(self):
        raise NotImplementedError("Você precisa criar o método descrever na classe do tipo específico")        


class Livro(ItemBiblioteca):
    def __init__(self, codigo, titulo, autor, ano, numero_pagina, editora):
        super().__init__(codigo, titulo, autor, ano)
        self.numero_pagina = numero_pagina
        self.editora = editora

    def descrever(self):
        return f"Livro: {self.titulo} | Autor: {self.autor} | Ano: {self.ano} | Páginas: {self.numero_pagina} | Editora: {self.editora} | Status: {self.status}"


class Revista(ItemBiblioteca):
    def __init__(self, codigo, titulo, autor, ano, numero_edicao, mes_publicacao):
        super().__init__(codigo, titulo, autor, ano)
        self.numero_edicao = numero_edicao
        self.mes_publicacao = mes_publicacao

    def descrever(self):
        return f"Revista: {self.titulo} | Autor: {self.autor} | Ano: {self.ano} | Edição: {self.numero_edicao} | Mês: {self.mes_publicacao} | Status: {self.status}"        


class Ebook(ItemBiblioteca):
    def __init__(self, codigo, titulo, autor, ano, formato_arquivo, tamanho_arquivo):
        super().__init__(codigo, titulo, autor, ano)
        self.formato_arquivo = formato_arquivo
        self.tamanho_arquivo = tamanho_arquivo

    def descrever(self):
        return f"Ebook: {self.titulo} | Autor: {self.autor} | Ano: {self.ano} | Formato: {self.formato_arquivo} | Tamanho: {self.tamanho_arquivo} | Status: {self.status}"     


class Usuario:
    def __init__(self, cpf, nome_completo, telefone):
        self.cpf = cpf 
        self.nome_completo = nome_completo
        self.telefone = telefone
        self.itens_emprestados = []

    def receber_item(self, item):
        resultado = item.emprestar()
        if "sucesso" in resultado:
            self.itens_emprestados.append(item)
            return resultado 
        return resultado

    def devolver_item(self, codigo_item):
         for item in self.itens_emprestados:
             if item.codigo == codigo_item:
                 mensagem = item.devolver()
                 self.itens_emprestados.remove(item)
                 return mensagem
         return "O item não está na sua lista de empréstimos"

    def descrever(self):
         return f"Usuário: {self.nome_completo} | CPF: {self.cpf} | Telefone: {self.telefone} | Itens emprestados: {len(self.itens_emprestados)}"


class Biblioteca:
    def __init__(self):
        self.acervo = [] 
        self.usuarios = []   

    def adicionar_item(self, item):
        self.acervo.append(item)
        return "Item adicionado ao acervo com sucesso!"
    
    def cadastra_usuarios(self, usuarios):
        self.usuarios.append(usuarios)
        return "Usuário cadastrado com sucesso!"
    
    def realizar_emprestimo(self, cpf, codigo_item):
        usuario_encontrado = None
        for usuario in self.usuarios:
            if usuario.cpf == cpf:
                usuario_encontrado = usuario
                break
        
        item_encontrado = None
        for item in self.acervo:
            if item.codigo == codigo_item:  
                item_encontrado = item
                break

        if usuario_encontrado and item_encontrado:
            return usuario_encontrado.receber_item(item_encontrado) 
        else:
            return "Não foi possível realizar o empréstimo. Verifique o CPF ou o código do item."

    def realizar_devolucao(self, cpf, codigo_item):
        usuario_encontrado = None
        for usuario in self.usuarios:
            if usuario.cpf == cpf:
                usuario_encontrado = usuario
                break

        item_encontrado = None
        for item in self.acervo:
            if item.codigo == codigo_item:
                item_encontrado = item
                break

        if usuario_encontrado and item_encontrado:
            return usuario_encontrado.devolver_item(codigo_item) 
        else:
            return " Não foi possível realizar a devolução. Verifique os dados informados."

    def listar_acervo(self):
        if not self.acervo:
            return " O acervo está vazio no momento."
        texto = "\n === LISTA DE ITENS NO ACERVO ===\n"
        for item in self.acervo:
            texto += f"- {item.descrever()}\n"
        return texto

    def listar_usuarios(self):
        if not self.usuarios:
            return " Nenhum usuário cadastrado no momento."
        texto = "\n === LISTA DE USUÁRIOS CADASTRADOS ===\n"
        for usuario in self.usuarios:
            texto += f"- {usuario.descrever()}\n"
        return texto


# ------------------- SISTEMA INTERATIVO COM MENU -------------------
def menu_principal():
    minha_biblioteca = Biblioteca()

    while True:
        print("\n" + "="*40)
        print(" SISTEMA DE GERENCIAMENTO DE BIBLIOTECA")
        print("="*40)
        print("1.  Adicionar Item ao Acervo")
        print("2.  Cadastrar Novo Usuário")
        print("3.  Realizar Empréstimo")
        print("4.  Realizar Devolução")
        print("5.  Listar Todo o Acervo")
        print("6.  Listar Todos os Usuários")
        print("0.  Sair do Sistema")
        print("="*40)

        opcao = input(" Escolha uma opção: ")

        if opcao == "1":
            print("\n--- TIPOS DE ITEM ---")
            print("1. Livro")
            print("2. Revista")
            print("3. Ebook")
            tipo = input("Escolha o tipo de item: ")

            codigo = input("Digite o código do item: ")
            titulo = input("Digite o título: ")
            autor = input("Digite o nome do autor: ")
            ano = input("Digite o ano de publicação: ")

            if tipo == "1":
                paginas = input("Digite o número de páginas: ")
                editora = input("Digite o nome da editora: ")
                novo_item = Livro(codigo, titulo, autor, ano, paginas, editora)
            elif tipo == "2":
                edicao = input("Digite o número da edição: ")
                mes = input("Digite o mês de publicação: ")
                novo_item = Revista(codigo, titulo, autor, ano, edicao, mes)
            elif tipo == "3":
                formato = input("Digite o formato do arquivo (ex: PDF, EPUB): ")
                tamanho = input("Digite o tamanho do arquivo (ex: 5MB): ")
                novo_item = Ebook(codigo, titulo, autor, ano, formato, tamanho)
            else:
                print(" Tipo inválido!")
                continue

            print(minha_biblioteca.adicionar_item(novo_item))

        elif opcao == "2":
            print("\n--- CADASTRO DE USUÁRIO ---")
            cpf = input("Digite o CPF (apenas números): ")
            nome = input("Digite o nome completo: ")
            telefone = input("Digite o telefone: ")
            novo_usuario = Usuario(cpf, nome, telefone)
            print(minha_biblioteca.cadastra_usuarios(novo_usuario))

        elif opcao == "3":
            print("\n--- REALIZAR EMPRÉSTIMO ---")
            cpf = input("Digite o CPF do usuário: ")
            cod_item = input("Digite o código do item a ser emprestado: ")
            print(minha_biblioteca.realizar_emprestimo(cpf, cod_item))

        elif opcao == "4":
            print("\n--- REALIZAR DEVOLUÇÃO ---")
            cpf = input("Digite o CPF do usuário: ")
            cod_item = input("Digite o código do item a ser devolvido: ")
            print(minha_biblioteca.realizar_devolucao(cpf, cod_item))

        elif opcao == "5":
            print(minha_biblioteca.listar_acervo())

        elif opcao == "6":
            print(minha_biblioteca.listar_usuarios())

        elif opcao == "0":
            print("\n Sistema encerrado com sucesso! Até mais!")
            break

        else:
            print(" Opção inválida! Digite um número entre 0 e 6.")


# Executa o sistema
if __name__ == "__main__":
    menu_principal()
    
