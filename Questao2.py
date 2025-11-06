print()
#Menu Cardápio
print('-----------Bem-vindo a Pizzaria do Simei Pereira Moura------------')
print('-------------------------Cardápio---------------------------------')
print('------------------------------------------------------------------')
print('---|  Tamanho   |   Pizza Salgada(PS)    |   Pizza Doce(PD)   |---')
print('---|     P      |      R$ 30.00          |       R$ 34.00     |---')
print('---|     M      |      R$ 45.00          |       R$ 48.00     |---')
print('---|     G      |      R$ 60.00          |       R$ 66.00     |---')
print('------------------------------------------------------------------')

valor = 0 #variavel para acumular os valores

while True: #loop para validar o sabor desejado
    print()
    saborDesejado = input('Entre com o sabor desejado (PS/PD): ').upper()
    if saborDesejado != 'PS' and saborDesejado != 'PD':
        print('Sabor invalido. Tente novamente')
        continue
    tamanho = input('Entre com o tamanho desejado (P/M/G): ').upper()
    if tamanho != 'P' and tamanho != 'M' and tamanho != 'G':
        print('Tamanho inválido. Tente novamente')
        continue
    if saborDesejado == 'PS' and tamanho == 'P':
        print(f'Voce pediu uma Pizza Salgada no tamanho {tamanho}: R$ 30.00')
        valor += 30.00 #valores são acumulados na variavel acumuladora
    elif saborDesejado == 'PS' and tamanho == 'M':
        print(f'Voce pediu uma Pizza Salgada no tamanho {tamanho}: R$ 45.00 ')
        valor += 45.00
    elif saborDesejado == 'PS' and tamanho == 'G':
        print(f'Voce pediu uma Pizza Salgada no tamanho {tamanho}: R$ 60.00')
        valor += 60.00
    elif saborDesejado == 'PD' and tamanho == 'P':
        print(f'Voce pediu uma Pizza Doce no tamanho {tamanho}: R$ 34.00')
        valor += 34.00
    elif saborDesejado == 'PD' and tamanho == 'M':
        print(f'Voce pediu uma Pizza Doce no tamanho {tamanho}: R$ 48.00')
        valor += 48.00
    elif saborDesejado == 'PD' and tamanho == 'G':
        print(f'Voce pediu uma Pizza Doce no tamanho {tamanho}: R$ 66.00')
        valor += 66.00
    print()
    adicionar = input('Deseja mais alguma coisa? (S/N): ').upper()


    if adicionar == 'S':
        continue #se digitar o S (sim) volta ao inicio

    else:
        print()
        print(f'O valor total a pagar: R$ {valor}') #valor total a pagar
        break








