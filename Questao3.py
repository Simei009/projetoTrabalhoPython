def escolha_tipo():
    #Descrição de tipo de madeira
    print('Entre com o tipo de Madeira desejada:')
    print('PIN - Tora de pinho')
    print('PER - Tora de Perola')
    print('MOG - Tora de Mogno')
    print('IPE - Tora de Ipe')
    print('IMB - Tora de Imbuia')

    tipoMadeira = 0
    while True:
        #Verificando se o tipo de madeira e valida
        tipo_Madeira = input('>> ').upper()
        if tipo_Madeira not in ['PIN', 'PER', 'MOG', 'IPE', 'IMB']:
            print('Escolha inválida, entre com o modelo novamente.')
            return escolha_tipo()
        #Valores de cada tipo de madeira
        if tipo_Madeira == 'PIN':
            tipoMadeira = 150.40
        elif tipo_Madeira == 'PER':
            tipoMadeira = 170.20
        elif tipo_Madeira == 'MOG':
            tipoMadeira = 190.90
        elif tipo_Madeira == 'IPE':
            tipoMadeira = 210.10
        elif tipo_Madeira == 'IMB':
            tipoMadeira = 220.70
        return tipoMadeira

def qtd_toras():
    while True: #implementando um loop para que a entrada da quantidade seja validada
        try:
            quantidadeToras = float(input('Entre com a quantidade de toras (m³): '))
            desconto = 0 #Variavel para armazenar o desconto
            #Decisão para verificação de quantidade de toras e aplicando o desconto
            if 1 <= quantidadeToras < 100:
                desconto = 0 #não tem desconto
            elif 100 <= quantidadeToras < 500:
                desconto = 4 / 100 #desconto de 4%
            elif 500 <= quantidadeToras < 1000:
                desconto = 9 / 100 #desconto de 9%
            elif 1000 <= quantidadeToras <= 2000:
                desconto = 16 / 100 # desconto de 16%
            else:
                print('Não aceitamos pedido com essa quantidade de toras.')
                print('Por favor, entre com a quantidade novamente.')
                return qtd_toras() #retorna para o inicio se a quantidade não for validade
            return quantidadeToras, desconto
        except ValueError:
            print('O valor deve ser numerico')
            continue

def transporte():
    #Menu para escolha do transporte
    print('Escolha o tipo de Transporte:')
    print('1 - Transporte Rodoviário - R$ 1000.00')
    print('2 - Transporte Ferroviário - R$ 2000.00')
    print('3 - Transporte Hidroviário - R$ 2500.00')

    while True:
        try:
            tipoTransporte = int(input('>> '))
            if tipoTransporte == 1:
                return 1000 #custo do transporte
            if tipoTransporte == 2:
                return 2000
            if tipoTransporte == 3:
                return 2500
            else:
                print('opção inválida, Tente novamente.')
                return transporte() #retorna para o inicio se a opção for inválida
        except ValueError:
            print('Opção Deve ser numerico!')
            continue

print('Bem vindo a Madeireira do Lenhador Simei Pereira Moura')#descrição de boas vindas
print()
#chamando as funções
tipoMadeira = escolha_tipo()
quantidadeToras, desconto = qtd_toras()
transporte = transporte()

#calculando o total
total = (tipoMadeira * quantidadeToras) * (1 - desconto) + transporte
print()
print(f'Total: R$ {total:.2f}')















