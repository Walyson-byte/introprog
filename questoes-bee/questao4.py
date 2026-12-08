positivos = []
cont = 0

for c in range(6):
    num = float(input(''))
    if num > 0:
        positivos.append(num)
        cont += 1

print(f"{cont} valores positivos")

media = sum(positivos) / len(positivos)
print(f"{media:.1f}")
