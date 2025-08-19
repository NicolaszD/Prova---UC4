""" Sistema de Inventário com IDs Únicos e Permanentes """
import os

class ProductNotFoundError(Exception):
    """Exceção personalizada para quando um produto não é encontrado no inventário."""
    
    def __init__(self, produto_nome: str = None, produto_id: str = None):
        if produto_nome and produto_id:
            mensagem = f"Produto '{produto_nome}' (ID: {produto_id}) não encontrado no inventário."
        elif produto_nome:
            mensagem = f"Produto '{produto_nome}' não encontrado no inventário."
        elif produto_id:
            mensagem = f"Produto com ID '{produto_id}' não encontrado no inventário."
        else:
            mensagem = "Produto não encontrado no inventário."
        
        super().__init__(mensagem)

class Produto:
    # Contador de classe para gerar IDs únicos e permanentes
    _contador_id = 1
    
    def __init__(self, nome: str, preco: float):
        # Atributos privados para encapsulamento
        self._nome = nome
        self._preco = preco
        # ID único e permanente baseado no contador
        self._id = f"P{str(Produto._contador_id).zfill(5)}"
        Produto._contador_id += 1
    
    # Propriedades para acesso controlado aos atributos
    @property
    def id(self):
        return self._id
    
    @property
    def nome(self):
        return self._nome
    
    @property
    def preco(self):
        return self._preco
    
    def __str__(self):
        return f"ID: {self._id} | {self._nome} - R$ {self._preco:.2f}"

class Eletronico(Produto):
    def __init__(self, nome: str, preco: float, garantia_meses: int):
        super().__init__(nome, preco)
        self._garantia_meses = garantia_meses
    
    @property
    def garantia_meses(self):
        return self._garantia_meses
    
    def __str__(self):
        return f"{super().__str__()} - Garantia: {self._garantia_meses} meses"

class Comida(Produto):
    def __init__(self, nome: str, preco: float, data_validade: str):
        super().__init__(nome, preco)
        self._data_validade = data_validade
    
    @property
    def data_validade(self):
        return self._data_validade
    
    def __str__(self):
        return f"{super().__str__()} - Validade: {self._data_validade}"

class Inventario:
    def __init__(self):
        # Lista privada para armazenar produtos
        self.__produtos = []
    
    def _encontrar_produto_por_nome(self, nome: str):
        """Método interno para encontrar produto pelo nome"""
        for produto in self.__produtos:
            if produto.nome.lower() == nome.lower():
                return produto
        return None
    
    def _encontrar_produto_por_id(self, produto_id: str):
        """Método interno para encontrar produto pelo ID"""
        for produto in self.__produtos:
            if produto.id == produto_id:
                return produto
        return None

    def add_product(self, produto):
        """Adiciona um produto ao inventário"""
        self.__produtos.append(produto)
        print(f"Produto '{produto.nome}' (ID: {produto.id}) adicionado com sucesso!")

    def remove_product(self, product_name: str):
        """Remove um produto pelo nome"""
        produto = self._encontrar_produto_por_nome(product_name)
        if produto:
            self.__produtos.remove(produto)
            print(f"Produto '{product_name}' (ID: {produto.id}) removido com sucesso!")
        else:
            raise ProductNotFoundError(produto_nome=product_name)
    
    def remove_product_by_id(self, product_id: str):
        """Remove um produto pelo ID"""
        produto = self._encontrar_produto_por_id(product_id)
        if produto:
            self.__produtos.remove(produto)
            print(f"Produto ID '{product_id}' removido com sucesso!")
        else:
            raise ProductNotFoundError(produto_id=product_id)
    
    def list_products(self):
        """Lista todos os produtos do inventário"""
        if not self.__produtos:
            print("\n----- Inventário vazio! -----")
            return
        
        print("\n" + "="*60)
        print("INVENTÁRIO - LISTA DE PRODUTOS")
        print("="*60)
        for produto in self.__produtos:
            print(produto)
        print("="*60)
        print(f"Total de produtos: {len(self.__produtos)}")
    
    def get_product(self, product_name: str):
        """Busca um produto pelo nome"""
        produto = self._encontrar_produto_por_nome(product_name)
        if produto:
            return produto
        raise ProductNotFoundError(produto_nome=product_name)
    
    def get_product_by_id(self, product_id: str):
        """Busca um produto pelo ID"""
        produto = self._encontrar_produto_por_id(product_id)
        if produto:
            return produto
        raise ProductNotFoundError(produto_id=product_id)
    
    def get_total_produtos(self):
        """Retorna o total de produtos no inventário"""
        return len(self.__produtos)

def limpar_tela():
    """Limpa a tela do terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_menu():
    """Exibe o menu de opções"""
    limpar_tela()
    print("\n" + "="*35)
    print("      SISTEMA DE INVENTÁRIO")
    print("="*35)
    print("1. Adicionar Produto")
    print("2. Remover Produto por Nome")
    print("3. Remover Produto por ID")
    print("4. Listar Todos os Produtos")
    print("5. Buscar Produto por Nome")
    print("6. Buscar Produto por ID")
    print("7. Estatísticas do Inventário")
    print("8. Sair do Programa")
    print("="*35)

def validar_entrada_numerica(mensagem: str, tipo=int):
    """Valida entrada numérica do usuário"""
    while True:
        try:
            valor = tipo(input(mensagem))
            if tipo == int and valor <= 0:
                print("Valor deve ser maior que zero!")
                continue
            return valor
        except ValueError:
            print(f"Erro: Digite um valor {tipo.__name__} válido!")

def criar_produto():
    """Cria um novo produto com validação"""
    limpar_tela()
    print("\n----- CRIAR NOVO PRODUTO -----")
    print("1. Produto Eletrônico")
    print("2. Produto Alimentício")
    print("3. Produto Genérico")
    
    try:
        tipo = validar_entrada_numerica("Escolha o tipo (1-3): ", int)
        
        nome = input("Nome do produto: ").strip()
        if not nome:
            print("Nome do produto não pode estar vazio!")
            input("\nPressione Enter para continuar...")
            return None
        
        preco = validar_entrada_numerica("Preço: R$ ", float)
        
        if tipo == 1:
            garantia = validar_entrada_numerica("Garantia (meses): ", int)
            return Eletronico(nome, preco, garantia)
        elif tipo == 2:
            validade = input("Data de validade (DD-MM-YYYY): ").strip()
            if not validade:
                print("Data de validade não pode estar vazia!")
                input("\nPressione Enter para continuar...")
                return None
            return Comida(nome, preco, validade)
        elif tipo == 3:
            return Produto(nome, preco)
        else:
            print("Opção inválida! Criando produto genérico.")
            return Produto(nome, preco)
            
    except KeyboardInterrupt:
        print("\nOperação cancelada pelo usuário.")
        return None

def mostrar_resultado(titulo: str, conteudo: str):
    """Exibe resultado formatado"""
    limpar_tela()
    print(f"\n=== {titulo.upper()} ===")
    print(conteudo)
    print("=" * (len(titulo) + 6))
    input("\nPressione Enter para continuar...")

def main():
    """Função principal"""
    inventario = Inventario()
    
    while True:
        try:
            mostrar_menu()
            opcao = validar_entrada_numerica("\nEscolha uma opção (1-8): ", int)
            
            if opcao == 1:
                produto = criar_produto()
                if produto:
                    inventario.add_product(produto)
                    input("\nPressione Enter para continuar...")
            
            elif opcao == 2:
                limpar_tela()
                print("\n--- REMOVER PRODUTO POR NOME ---")
                nome = input("Nome do produto a remover: ").strip()
                try:
                    inventario.remove_product(nome)
                    input("\nPressione Enter para continuar...")
                except ProductNotFoundError as e:
                    mostrar_resultado("ERRO", f"❌ {e}")
            
            elif opcao == 3:
                limpar_tela()
                print("\n--- REMOVER PRODUTO POR ID ---")
                product_id = input("ID do produto a remover (ex: P00001): ").strip()
                try:
                    inventario.remove_product_by_id(product_id)
                    input("\nPressione Enter para continuar...")
                except ProductNotFoundError as e:
                    mostrar_resultado("ERRO", f"❌ {e}")
            
            elif opcao == 4:
                limpar_tela()
                inventario.list_products()
                input("\nPressione Enter para continuar...")
            
            elif opcao == 5:
                limpar_tela()
                print("\n--- BUSCAR PRODUTO POR NOME ---")
                nome = input("Nome do produto a buscar: ").strip()
                try:
                    produto = inventario.get_product(nome)
                    mostrar_resultado("PRODUTO ENCONTRADO", f"✅ {produto}")
                except ProductNotFoundError as e:
                    mostrar_resultado("ERRO", f"❌ {e}")
            
            elif opcao == 6:
                limpar_tela()
                print("\n--- BUSCAR PRODUTO POR ID ---")
                product_id = input("ID do produto a buscar (ex: P00001): ").strip()
                try:
                    produto = inventario.get_product_by_id(product_id)
                    mostrar_resultado("PRODUTO ENCONTRADO", f"✅ {produto}")
                except ProductNotFoundError as e:
                    mostrar_resultado("ERRO", f"❌ {e}")
            
            elif opcao == 7:
                limpar_tela()
                total = inventario.get_total_produtos()
                mostrar_resultado("ESTATÍSTICAS", f"Total de produtos no inventário: {total}")
            
            elif opcao == 8:
                limpar_tela()
                print("Obrigado por usar o sistema! 👋")
                break
            
            else:
                mostrar_resultado("OPÇÃO INVÁLIDA", "Escolha entre 1 e 8.")
                
        except KeyboardInterrupt:
            limpar_tela()
            print("\nPrograma interrompido pelo usuário.")
            break
        except Exception as e:
            mostrar_resultado("ERRO INESPERADO", f"Ocorreu um erro: {e}")

if __name__ == "__main__":
    main()