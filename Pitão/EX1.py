import datetime
import os

# Dados do sistema
produtos = {}
vendas = []
venda_atual = []

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def menu_principal():
    limpar_tela()
    print("=== SISTEMA DE PDV ===")
    print("1. Cadastrar Produto")
    print("2. Realizar Venda")
    print("3. Relatório de Vendas")
    print("4. Sair")
    opcao = input("Escolha uma opção: ")
    return opcao

def cadastrar_produto():
    limpar_tela()
    print("=== CADASTRO DE PRODUTO ===")
    codigo = input("Código do produto: ")
    nome = input("Nome do produto: ")
    preco = float(input("Preço unitário: "))
    quantidade = int(input("Quantidade em estoque: "))
    
    produtos[codigo] = {
        'nome': nome,
        'preco': preco,
        'quantidade': quantidade
    }
    print(f"Produto {nome} cadastrado com sucesso!")
    input("Pressione Enter para continuar...")

def realizar_venda():
    global venda_atual
    venda_atual = []
    total_venda = 0.0
    
    while True:
        limpar_tela()
        print("=== REALIZAR VENDA ===")
        print("Itens na venda atual:")
        for item in venda_atual:
            print(f"{item['quantidade']}x {item['nome']} - R${item['subtotal']:.2f}")
        print(f"Total: R${total_venda:.2f}")
        print("\n1. Adicionar Item")
        print("2. Finalizar Venda")
        print("3. Cancelar Venda")
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            codigo = input("Digite o código do produto: ")
            if codigo in produtos:
                produto = produtos[codigo]
                quantidade = int(input(f"Quantidade de {produto['nome']}: "))
                
                if quantidade <= produto['quantidade']:
                    subtotal = quantidade * produto['preco']
                    venda_atual.append({
                        'codigo': codigo,
                        'nome': produto['nome'],
                        'quantidade': quantidade,
                        'preco_unitario': produto['preco'],
                        'subtotal': subtotal
                    })
                    total_venda += subtotal
                    # Atualiza estoque
                    produtos[codigo]['quantidade'] -= quantidade
                else:
                    print("Quantidade em estoque insuficiente!")
                    input("Pressione Enter para continuar...")
            else:
                print("Produto não encontrado!")
                input("Pressione Enter para continuar...")
                
        elif opcao == '2':
            if len(venda_atual) > 0:
                emitir_nota_fiscal(total_venda)
                vendas.append({
                    'data': datetime.datetime.now(),
                    'itens': venda_atual.copy(),
                    'total': total_venda
                })
                venda_atual = []
                total_venda = 0.0
                break
            else:
                print("Nenhum item adicionado à venda!")
                input("Pressione Enter para continuar...")
                
        elif opcao == '3':
            # Devolve os produtos ao estoque
            for item in venda_atual:
                produtos[item['codigo']]['quantidade'] += item['quantidade']
            venda_atual = []
            total_venda = 0.0
            print("Venda cancelada!")
            input("Pressione Enter para continuar...")
            break
            
        else:
            print("Opção inválida!")
            input("Pressione Enter para continuar...")

def emitir_nota_fiscal(total):
    limpar_tela()
    print("=== NOTA FISCAL ===")
    print(f"Data: {datetime.datetime.now()}")
    print("\nITENS:")
    for item in venda_atual:
        print(f"{item['quantidade']}x {item['nome']} - R${item['preco_unitario']:.2f} = R${item['subtotal']:.2f}")
    print("\n" + "="*30)
    print(f"TOTAL: R${total:.2f}")
    print("="*30)
    print("\nObrigado pela preferência!")
    input("\nPressione Enter para continuar...")

def relatorio_vendas():
    limpar_tela()
    print("=== RELATÓRIO DE VENDAS ===")
    if not vendas:
        print("Nenhuma venda registrada.")
    else:
        total_geral = 0.0
        for i, venda in enumerate(vendas, 1):
            print(f"\nVenda #{i} - {venda['data']}")
            for item in venda['itens']:
                print(f"  {item['quantidade']}x {item['nome']} - R${item['subtotal']:.2f}")
            print(f"Total: R${venda['total']:.2f}")
            total_geral += venda['total']
        print("\n" + "="*30)
        print(f"TOTAL GERAL: R${total_geral:.2f}")
    input("\nPressione Enter para continuar...")

# Programa principal
if __name__ == "__main__":
    # Adicionando alguns produtos para teste
    produtos['001'] = {'nome': 'Coca-Cola Lata', 'preco': 5.00, 'quantidade': 50}
    produtos['002'] = {'nome': 'Pepsi Lata', 'preco': 4.50, 'quantidade': 50}
    produtos['003'] = {'nome': 'Batata Chips', 'preco': 7.90, 'quantidade': 30}
    
    while True:
        opcao = menu_principal()
        
        if opcao == '1':
            cadastrar_produto()
        elif opcao == '2':
            realizar_venda()
        elif opcao == '3':
            relatorio_vendas()
        elif opcao == '4':
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida!")
            input("Pressione Enter para continuar...")