# FUNÇÕES BASES
import json
from datetime import datetime

def salvar_dados():
    dados = {
        "receitas": receitas,
        "despesas": despesas
    }

    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

def carregar_dados():
    try:
        with open("dados.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        receitas.extend(dados.get("receitas", []))
        despesas.extend(dados.get("despesas", []))

    except FileNotFoundError:
        pass
    except json.JSONDecodeError:
        pass

    # LISTAS
receitas = []
despesas = []
carregar_dados()

## FUNÇÕES AUXILIARES
def pedir_valor(tipo):
    while True:
        try:
            valor = float(input(f"Digite o valor da {tipo}: "))
            if valor <= 0:
                print("Digite um valor maior que 0!")
                continue
    
            return valor
    
        except ValueError:
            print("Digite um valor válido!")

def pedir_texto(mensagem):
     while True:
                texto = input(mensagem).strip()
     
                if texto.strip() == "":
                    print("Este campo não pode ficar vazio!")
                    continue

                return texto

##FUNÇÕES DO SISTEMA
def mostrar_menu():
    print("=" * 50)
    print("              💰 MEU CONTROLE FINANCEIRO")
    print("=" * 50)

    print("""
    1 - 💵 Adicionar receita
    2 - 💸 Adicionar despesa
    3 - 📋 Ver movimentações
    4 - 📊 Resumo financeiro
    5 - 🔎 Filtrar por categoria
    6 - 📅 Filtrar por período
    7 - ✏️  Editar movimentação
    8 - 🗑️  Excluir movimentação
    9 - 🚪 Sair
    """)

    print("=" * 50)


def adicionar_receita():
    print("Você escolheu adicionar receita! 💰")
    
    #informações do usuário
    print("💵" *25)
    
    #Campos
    valor = pedir_valor("receita")
    descricao = pedir_texto("Digite a descrição: ")
    categoria = pedir_texto("Digite a categoria: ")
    data = datetime.now().strftime("%d/%m/%Y")

    #dicionário
    receita = {
            "valor": valor,
            "descrição": descricao,
            "categoria": categoria,
            "data": data
        }
    
    #adicionar no dicionário
    receitas.append(receita)
    salvar_dados()

    # mensagem de confirmação:
    print("Receita adicionada com sucesso! 💰 ")

def adicionar_despesa():
    print("Você escolheu adicionar uma despesa! 💰 ")

    #informações do usuário
    print("💸" *25)

    valor = pedir_valor("despesa")
    descricao = pedir_texto("Digite a descrição: ")
    categoria = pedir_texto("Digite a categoria: ")
    data = datetime.now().strftime("%d/%m/%Y")

    #dicionário
    despesa = {
            "valor": valor,
            "descrição": descricao,
            "categoria": categoria,
            "data": data
        }
                
    #adicionar no dicionário
    despesas.append(despesa)
    salvar_dados()

    # mensagem de confirmação:
    print("Despesa adicionada com sucesso! 💰")

def mostrar_movimentacoes():
    print("Você escolheu ver suas movimentações bancárias! 📋 ")
    
    #receitas
    print("=" *25)
    print("💵 RECEITAS:")
    
    for i, receita in enumerate(receitas, start=1):
        print (f"{i} - {receita['descrição']} - R$ {receita['valor']:.2f} - {receita['categoria']} - {receita.get('data','Sem data')}")
    
    #despesas
    print("=" *25)
    print("💸 DESPESAS:")
    
    for i, despesa in enumerate(despesas, start=1):
        print(f"{i} - {despesa['descrição']} - R$ {despesa['valor']:.2f} - {despesa['categoria']} - {despesa.get('data', 'Sem data')}")    

def mostrar_resumo():
    print("Você escolheu ver seu resumo financeiro!")
    
    print("= " *25)
    print("📊 MEU RESUMO FINANCEIRO")
    print("= " *25)
    
    total_receitas = 0
    
    for receita in receitas:
        total_receitas += receita["valor"]
    
    print(f"Total de Receitas: R${total_receitas:.2f}")
    
    total_despesas = 0
            
    for despesa in despesas:
        total_despesas += despesa["valor"]
            
    print(f"Total de Despesas: R${total_despesas:.2f}")

    saldo = total_receitas - total_despesas

    print("-" *25)
    print(f"Saldo Atual: R${saldo:.2f}")

    print('-'*25)
    print(f"Quantidade de Receitas: {len(receitas)}")
    print(f"Quantidade de Despesas: {len(despesas)}")

    if despesas:
        maior_despesa = max(despesas, key=lambda despesa: despesa["valor"])

        print(
        f"Maior despesa: {maior_despesa['descrição']} - "
        f"R$ {maior_despesa['valor']:.2f}"
        )

    else:
        print("Maior despesa: Nenhuma despesa cadastrada")

    if total_receitas > 0:
        percentual_despesas = (total_despesas / total_receitas) * 100
        print(f"Percentual das receitas gasto: {percentual_despesas:.2f}%")
    else:
        print("Percentual das receitas gasto: 0.00%")

def mostrar_categoria():
    print("Você escolheu filtrar por categoria!")
    
    #categoria que o usário irá escolher
    categoria_usuario = input("Digite a categoria escolhida:")
    
    #cálculo da soma
    despesas_categoria = 0
    encontrou = False

    categoria_formatada = categoria_usuario.upper()
    
    print("-" *25)
    print(f"GASTOS COM {categoria_formatada}")
    print("-" *25)
    
    #filtrar categoria
    for i, despesa in enumerate(despesas, start=1):            
        if despesa["categoria"].lower() == categoria_usuario.lower():
            #despesas da categoria
            print (f"{i} - {despesa['descrição']} - R$ {despesa['valor']:.2f}")

            encontrou = True
            despesas_categoria += despesa["valor"]

    if not encontrou:
        print("Categoria não encontrada.")
    
    #total de despesas
    print("-" *25)
    print(f"Total de Despesas: R${despesas_categoria:.2f}")    

def filtrar_por_data():
    print("-"*25)
    print("FILTRAR POR DATA")
    print("-"*25)

    data_inicial = input("Digite a data inicial (DD/MM/AAAA): ")
    data_final = input("Digite a data final (DD/MM/AAAA): ")

    data_inicial = datetime.strptime(data_inicial, "%d/%m/%Y")
    data_final = datetime.strptime(data_final, "%d/%m/%Y")

    receitas_periodo = []

    for receita in receitas:
        if "data" in receita:
            data_receita = datetime.strptime(receita["data"], "%d/%m/%Y")

            if data_inicial <= data_receita <= data_final:
                receitas_periodo.append(receita)

    print("-" * 25)
    print("RECEITAS DO PERÍODO")
    print("-" * 25)

    for i, receita in enumerate(receitas_periodo, start=1):
        print(f"{i} - {receita['descrição']} - R$ {receita['valor']:.2f} - {receita['data']}")

    total_receitas_periodo = 0

    for receita in receitas_periodo:
        total_receitas_periodo += receita["valor"]
        print(f"Total de Receitas: R$ {total_receitas_periodo:.2f}")

    despesas_periodo = []

    for despesa in despesas:
        if "data" in despesa:
            data_despesa = datetime.strptime(despesa["data"], "%d/%m/%Y")

            if data_inicial <= data_despesa <= data_final:
                despesas_periodo.append(despesa)

    print("-" * 25)
    print("DESPESAS DO PERÍODO")
    print("-" * 25)

    for i, despesa in enumerate(despesas_periodo, start=1):
        print(f"{i} - {despesa['descrição']} - R$ {despesa['valor']:.2f} - {despesa['data']}")

    total_despesas_periodo = 0
        
    for despesa in despesas_periodo:
        total_despesas_periodo += despesa["valor"]
        print(f"Total de Despesas: R$ {total_despesas_periodo:.2f}")

    print("-"*25)
    saldo_periodo = total_receitas_periodo - total_despesas_periodo
    print(f"Saldo do Período: R$ {saldo_periodo:.2f}")

def editar_movimentacao():
    print("-" * 25)
    print("EDITAR MOVIMENTAÇÃO")
    print("-" * 25)

    print("1 - Receita")
    print("2 - Despesa")

    tipo = pedir_opcao()

    if tipo == 1:
        for i, receita in enumerate(receitas, start=1):
            print(
                f"{i} - {receita['descrição']} - "
                f"R$ {receita['valor']:.2f} - "
                f"{receita['categoria']}"
                )

    elif tipo == 2:
        for i, despesa in enumerate(despesas, start=1):
                print(
                f"{i} - {despesa['descrição']} - "
                f"R$ {despesa['valor']:.2f} - "
                f"{despesa['categoria']}"
                )

    numero = int(input("Digite o número da movimentação que deseja editar: "))
    indice = numero - 1 

    if tipo == 1:
        if 0 <= indice < len(receitas):
            receita = receitas[indice]

            print("-" * 25)
            print("MOVIMENTAÇÃO SELECIONADA")
            print("-" * 25)
            print(f"Descrição: {receita['descrição']}")
            print(f"Valor: R$ {receita['valor']:.2f}")
            print(f"Categoria: {receita['categoria']}")

            print("-" * 25)
            print("O QUE DESEJA ALTERAR?")
            print("-" * 25)
            print("1 - Valor")
            print("2 - Descrição")
            print("3 - Categoria")
            print("4 - Cancelar")
            
            alteracao = int(input("Escolha uma opção: "))
            
            if alteracao == 1:
                receita["valor"] = pedir_valor("receita")
                salvar_dados()
                print("Movimentação alterada com sucesso!")
            
            elif alteracao == 2:
                receita["descrição"] = pedir_texto("Digite a nova descrição: ")
                salvar_dados()
                print("Movimentação alterada com sucesso!")
            
            elif alteracao == 3:
                receita["categoria"] = pedir_texto("Digite a nova categoria: ")
                salvar_dados()
                print("Movimentação alterada com sucesso!")
            
            elif alteracao == 4:
                print("Edição cancelada!")
            
            else:
                print("Opção inválida!")

    elif tipo == 2:
        if 0 <= indice < len(despesas):
            despesa = despesas[indice]

            print("-" * 25)
            print("MOVIMENTAÇÃO SELECIONADA")
            print("-" * 25)
            print(f"Descrição: {despesa['descrição']}")
            print(f"Valor: R$ {despesa['valor']:.2f}")
            print(f"Categoria: {despesa['categoria']}")


            print("-" * 25)
            print("O QUE DESEJA ALTERAR?")
            print("-" * 25)
            print("1 - Valor")
            print("2 - Descrição")
            print("3 - Categoria")
            print("4 - Cancelar")
            
            alteracao = int(input("Escolha uma opção: "))
            
            if alteracao == 1:
                despesa["valor"] = pedir_valor("despesa")
                salvar_dados()
                print("Movimentação alterada com sucesso!")
            
            elif alteracao == 2:
                despesa["descrição"] = pedir_texto("Digite a nova descrição: ")
                salvar_dados()
                print("Movimentação alterada com sucesso!")
            
            elif alteracao == 3:
                despesa["categoria"] = pedir_texto("Digite a nova categoria: ")
                salvar_dados()
                print("Movimentação alterada com sucesso!")
            
            elif alteracao == 4:
                print("Edição cancelada!")
            
            else:
                print("Opção inválida!")

    else:
        print("Movimentação inválida!")

def excluir_movimentacao():
    print("-" *25)
    print("EXCLUIR MOVIMENTAÇÃO")
    print("\n1-Receita; \n2-Despesa")

    tipo = int(input("Escolha uma opção: "))

    if tipo == 1:
        print("-" * 25)
        print("RECEITAS")
        print("-" * 25)

        for i, receita in enumerate(receitas, start=1):
            print(f"{i} - {receita['descrição']} - R$ {receita['valor']:.2f}")

    elif tipo == 2:
        print("-" * 25)
        print("DESPESAS")
        print("-" * 25)

        for i, despesa in enumerate(despesas, start=1):
            print(f"{i} - {despesa['descrição']} - R$ {despesa['valor']:.2f}")

    else:
        print("Opção inválida!")

    excluir = int(input("Digite o número da movimentação que deseja excluir:"))

    indice = excluir - 1

    if tipo == 1:
        if 0 <= indice < len(receitas):
            receita = receitas[indice]
            print(f"Movimentação selecionada: {receita['descrição']} - R$ {receita['valor']:.2f}")
            confirmar = input("Tem certeza que deseja excluir? (s/n): ")
            if confirmar.lower() == "s":
                receitas.pop(indice)
                salvar_dados()
                print("Movimentação excluída com sucesso!")
            else:
                print("Exclusão cancelada.")

        else:
            print("Movimentação inválida!")


    elif tipo == 2:
        if 0 <= indice < len(despesas):
            despesa = despesas[indice]
            print(f"Movimentação selecionada: {despesa['descrição']} - R$ {despesa['valor']:.2f}")
            confirmar = input("Tem certeza que deseja excluir? (s/n): ")
            if confirmar.lower() == "s":
                despesas.pop(indice)
                salvar_dados()
                print("Movimentação excluída com sucesso!")
            else:
                print("Movimentação cancelada.")

        else:
            print("Movimentação Inválida!")

def pedir_opcao():
    while True:
        try:
            opcao = int(input("Escolha uma opção: "))

            if 1 <= opcao <= 9:
                return opcao

            print("Escolha uma opção entre 1 e 9")

        except ValueError:
            print("Você precisa digitar um número!")

## PROGRAMA PRINCIPAL
opcao = 0

while opcao != 9:
    # título
    mostrar_menu()

    opcao = pedir_opcao()

    if opcao == 1:
        adicionar_receita()

    elif opcao == 2:
        adicionar_despesa()
                
    elif opcao == 3:
        mostrar_movimentacoes()

    elif opcao == 4:
        mostrar_resumo()

    elif opcao == 5:
        mostrar_categoria()

    elif opcao == 6:
        filtrar_por_data()

    elif opcao == 7:
        editar_movimentacao()

    elif opcao == 8:
        excluir_movimentacao()

    elif opcao !=9:
        print("Opção Inválida")

print("Programa Encerrado")