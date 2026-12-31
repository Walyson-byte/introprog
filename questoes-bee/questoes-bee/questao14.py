n = int(input(''))

for c in range(n):
    cod = input('').strip().split()
    tamanho = len(cod)

    for i in range(tamanho):
        print(cod[i][0], end="")
    print()
