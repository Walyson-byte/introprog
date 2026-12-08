lista = []

cods = {'1':'Álcool',
        '2':'Gasolina',
        '3':'Diesel',
        '4':'Fim'}


while True:
    combustivel = input()
    lista.append(combustivel)
    if combustivel == '4':
        break
    elif combustivel < '1' and combustivel > '4':
        continue

# SAIDA #
print('MUITO OBRIGADO')
print(f"Alcool: {lista.count('1')}")
print(f"Gasolina: {lista.count('2')}")
print(f"Diesel: {lista.count('3')}")
