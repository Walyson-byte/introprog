a, b = map(int, input().split())

horas = 0

if a == b:
    horas = 24

else:
    while a != b:
        a += 1
        horas += 1
        if a == 24:
            a = 0

print(f'O JOGO DUROU {horas} HORA(S)')
