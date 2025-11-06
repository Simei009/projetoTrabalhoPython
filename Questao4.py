#Lista para armazenar os dados e variável global
lista_contatos = []
id_global = 4297913

#funcão de cadastro
def cadastrar_contato(id):
    print('--------------------------------------------------')
    print('-------------MENU CADASTRAR CONTATO---------------')
    print(f'Id do Contato: {id}')
    nome = input('Por favor entre com o nome do Contato: ')
    atividade = input('Por favor entre com a Atividade do contato: ')
    telefone = input('Por favor entre com o telefone do contato: ')
    #em seguida os dados e armazenado em um dicionário.
    dicionario_contatos = {'id': id, 'nome': nome, 'Atividade': atividade, 'telefone': telefone}
    #adicionamos uma copia da lista de contatos
    lista_contatos.append(dicionario_contatos.copy())

#funçao de consulta contatos
def consultar_contatos():
    print('-----------------------------------------------')
    print('----------MENU CONSULTAR CONTATOS--------------')
    while True:
        opcaoConsulta = int(input('Escolha a opção desejada: \n' +
                              '1 - Consultar Todos os Contatos \n'+
                              '2 - Consultar Contato por id \n' +
                              '3 - Consultar Contato(s) por Atividade \n'+
                              '4 - Retornar \n'+
                              '>> '))
        if opcaoConsulta == 1:
            for contato in lista_contatos: #aqui adicionamos cada item da lista
                for id, dados in contato.items():
                    print(f'{id}: {dados}')
                print()
        elif opcaoConsulta == 2:
            id_desejado = int(input('Digite o id do contato: '))
            for contato in lista_contatos:
                if contato['id'] == id_desejado:
                    print('-----------------------------------')
                    for id, dados in contato.items():
                        print(f'{id}: {dados}')
                    print('----------------------------')
        elif opcaoConsulta == 3:
            id_desejado = input('Digite a Atividade do(s) Contato(s): ')
            for contato in lista_contatos:
                if contato['Atividade'] == id_desejado:
                    print('--------------------')
                    for id, dados in contato.items():
                        print(f'{id}: {dados}')
                    print('-------------------')
        elif opcaoConsulta == 4:
            return #sai da função e retorna para o codigo principal
        else: #se digitar opção diferente
            print('Opção inválida.')
            continue #enquanto nao digitar a opção correta, vai ficar retornando

def listar_contatos():
    print('-----------------------------------------')
    print('--------LISTA DE CONTATOS----------------')
    if not lista_contatos:
        print('Nenhum contato cadastrado.')
        return
    for contato in lista_contatos:
        print('-------------------------------------')
        print(f'Id: {contato['id']}')
        print(f'Nome: {contato['nome']}')
        print(f'Atividade: {contato['Atividade']}')
        print(f'Telefone: {contato['telefone']}')
        print('-------------------------------------')

#função remover contato
def remover_contato():
    print('------------------------------------------')
    print('---------MENU REMOVER CONTATO-------------')
    id_desejado = int(input('Digite o id do contato a ser removido: '))
    for contato in lista_contatos:
        if contato ['id'] == id_desejado:
            lista_contatos.remove(contato)
            print('Contato removido com sucesso!')
print('-' *80)
print('Bem vindo a Lista de Contatos do Simei Pereira Moura')
while True:
    print('----------------------------------------')
    print('--------MENU PRINCIPAL------------------')
    opcao_menu = int(input('Escolha a opção desejada: \n' +
                           '1 - Cadastrar Contato \n' +
                           '2 - Consultar Contato(s) \n' +
                           '3 - Remover Contato \n' +
                           '4 - Sair \n'+
                            '5 - Listar Todos os Contatos \n'+
                           '>> '
                           ))
    if opcao_menu == 1:
        id_global += 1 #adiciona mais um contato
        cadastrar_contato(id_global)
    elif opcao_menu == 2:
        consultar_contatos()
    elif opcao_menu == 3:
        remover_contato()
    elif opcao_menu == 4:
        print('Encerrando Sistema........')
        break # encerra aqui o programa
    elif opcao_menu == 5:
        listar_contatos()
    else:
        print('Opção inválida.')
        continue












