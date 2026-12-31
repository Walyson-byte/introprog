casos = int(input(''))

total_quantia = 0

coelhos = 0
ratos = 0
sapos = 0

for c in range(casos):
    quantia, tipo = input().split()
    quantia = int(quantia)
    total_quantia += quantia

    if tipo == 'C' or tipo == 'c':
        coelhos += quantia
    elif tipo == 'R' or tipo == 'r':
        ratos += quantia
    elif tipo == 'S' or tipo == 's':
        sapos += quantia

print(f"Total: {total_quantia} cobaias")
print(f"Total de coelhos: {coelhos}")
print(f"Total de ratos: {ratos}")
print(f"Total de sapos: {sapos}")

print(f"Percentual de coelhos: {(coelhos / total_quantia) * 100:.2f} %")

print(f"Percentual de ratos: {(ratos / total_quantia) * 100:.2f} %")

print(f"Percentual de sapos: {(sapos / total_quantia) * 100:.2f} %")
