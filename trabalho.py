# ==============================================================================
# SISTEMA DE CONTROLE DE GASTOS PESSOAIS
# ==============================================================================

renda_mensal = 0.0
lista_despesas = []  


def exibir_menu():
    #Exibe as opções do sistema na tela.
    print("\n" + "=" * 40)
    print("      SISTEMA DE CONTROLE DE GASTOS      ")
    print("=" * 40)
    print("1. Definir Renda Mensal")
    print("2. Adicionar Nova Despesa")
    print("3. Visualizar Relatório Geral")
    print("4. Filtrar Despesas por Categoria")
    print("5. Ver Resumo por Categoria")
    print("0. Sair do Programa")
    print("=" * 40)


def definir_renda():
    #Definir renda mensal do usuário.
    try:
        valor = float(input("Digite o valor da sua renda mensal (R$): "))
        if valor < 0:
            print("Erro: A renda não pode ser um valor negativo.")
        else:
            renda_mensal = valor
            print(f"Sucesso! Renda definida para: R$ {renda_mensal:.2f}")
    except ValueError:
        print("Erro: Digite apenas números válidos (use ponto para centavos).")


def adicionar_despesa():
   #adicionar uma nova despesa
    
    nome = input("Digite o nome da despesa: ").strip()
    if nome == "":
        print("Erro: O nome da despesa não pode ficar vazio.")
        return

    print("\nCategorias: Alimentação, Lazer, Casa, Outros")
    categoria = input("Digite a categoria da despesa: ").strip().capitalize()
    if categoria == "":
        categoria = "Outros"

    try:
        valor = float(input("Digite o valor da despesa (R$): "))
        if valor <= 0:
            print("Erro: O valor da despesa deve ser maior que zero.")
            return
    except ValueError:
        print("Erro: Digite apenas números válidos.")
        return

    nova_despesa = {
        "nome": nome,
        "categoria": categoria,
        "valor": valor
    }
    
    lista_despesas.append(nova_despesa)
    print(f"! Despesa '{nome}' adicionada com sucesso.")


def visualizar_relatorio():
    #Exibe um relatório de todas as despesas e o saldo atual.

    print(f"Renda Mensal Cadastrada: R$ {renda_mensal:.2f}")
    print("-" * 50)
    
    if len(lista_despesas) == 0:
        print("Nenhuma despesa cadastrada até o momento.")
        print("-" * 50)
        print(f"Saldo Disponível: R$ {renda_mensal:.2f}")
        return

    total_gastos = 0.0
    
    print(f"{'Item':<20} | {'Categoria':<15} | {'Valor (R$)':<10}")
    print("-" * 50)
    
    for despesa in lista_despesas:
        print(f"{despesa['nome']:<20} | {despesa['categoria']:<15} | R$ {despesa['valor']:<10.2f}")
        total_gastos += despesa['valor']
        
    saldo_restante = renda_mensal - total_gastos
    
    print("-" * 50)
    print(f"Total de Gastos: R$ {total_gastos:.2f}")
    

    if saldo_restante < 0:
        print(f"SALDO NEGATIVO! Você estourou o orçamento em: R$ {abs(saldo_restante):.2f}")
    else:
        print(f"Saldo Restante Disponível: R$ {saldo_restante:.2f}")


def filtrar_por_categoria():
    #Exibe apenas as despesas de uma categoria escolhida.

    if len(lista_despesas) == 0:
        print("Não há despesas cadastradas para filtrar.")
        return

    cat_procurada = input("Digite a categoria que deseja buscar: ").strip().capitalize()
    
    encontrou = False
    subtotal = 0.0
    
    print("-" * 50)
    print(f"Resultados para a categoria: {cat_procurada}")
    print("-" * 50)
    
    for despesa in lista_despesas:
        if despesa['categoria'] == cat_procurada:
            print(f"- {despesa['nome']}: R$ {despesa['valor']:.2f}")
            subtotal += despesa['valor']
            encontrou = True
            
    if not encontrou:
        print("Nenhuma despesa encontrada para esta categoria.")
    else:
        print("-" * 50)
        print(f"Total gasto nesta categoria: R$ {subtotal:.2f}")


def resumo_categorias():
    #Mostra o total gasto acumulado em cada categoria cadastrada.

    if len(lista_despesas) == 0:
        print("Nenhuma despesa cadastrada.")
        return

   
    categorias_processadas = []

    for despesa in lista_despesas:
        cat = despesa['categoria']
        
     
        if cat not in categorias_processadas:
            total_cat = 0.0
            for d in lista_despesas:
                if d['categoria'] == cat:
                    total_cat += d['valor']
            
            print(f"Categoria: {cat:<15} | Total: R$ {total_cat:.2f}")
            categorias_processadas.append(cat)



loop_principal = True

while loop_principal:
    exibir_menu()
    opcao = input("Escolha uma opção (0-5): ").strip()
    
    if opcao == "1":
        definir_renda()
    elif opcao == "2":
        adicionar_despesa()
    elif opcao == "3":
        visualizar_relatorio()
    elif opcao == "4":
        filtrar_por_categoria()
    elif opcao == "5":
        resumo_categorias()
    elif opcao == "0":
        print("\nObrigado por acessar o Sistema de Controle de Gastos. Até logo!")
        loop_principal = False
    else:
        print("\nOpção inválida! Por favor, escolha um número de 0 a 5.")
