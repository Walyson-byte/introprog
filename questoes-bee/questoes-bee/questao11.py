lista = []

while True:
    idade = int(input(''))
    lista.append(idade)
    if idade < 0:
        lista.pop()
        break

media = sum(lista) / len(lista)
print(f"{media:.2f}")
