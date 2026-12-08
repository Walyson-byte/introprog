n = int(input(''))

total_s = 0
total_b = 0
total_a = 0

acerto_s = 0
acerto_b = 0
acerto_a = 0

for c in range(n):
    nome = input('')
    s,b,a = map(int, input().split())
    total_s += s
    total_b += b
    total_a += a

    c,r,f = map(int, input().split())
    acerto_s += c
    acerto_b += r
    acerto_a += f

porcentagem_s = (acerto_s / total_s) * 100
porcentagem_b = (acerto_b / total_b) * 100
porcentagem_a = (acerto_a / total_a) * 100

print(f"Pontos de Saque: {porcentagem_s:.2f} %.")
print(f"Pontos de Bloqueio: {porcentagem_b:.2f} %.")
print(f"Pontos de Ataque: {porcentagem_a:.2f} %.")
