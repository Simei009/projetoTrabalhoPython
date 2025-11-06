print()
print('Bem vindo ao Sistema do Simei Pereira Moura')
valorBase = float(input('Informe o valor Base do plano: R$ '))
idade = int(input('Informe a idade do cliente:  '))
#estrutura de decisão abaixo, informando a idade e calculo do valor conforme idade
if (idade >= 0 and idade < 19):
    valorMensal = valorBase * 100 / 100

elif (idade >= 19 and idade < 29):
    valorMensal = valorBase * 150 / 100

elif (idade >= 29 and idade < 39):
    valorMensal = valorBase * 225 / 100

elif (idade >= 39 and idade < 49):
    valorMensal = valorBase * 240 / 100

elif (idade >= 49 and idade < 59):
    valorMensal = valorBase * 350 / 100

else:
    valorMensal = valorBase * 600 / 100

print(f'O valor mensal do plano é de: R$ {valorMensal:.2f}')#informa o valor mensal do plano



