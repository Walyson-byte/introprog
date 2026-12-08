grenais = 0

vitoria_inter = 0
vitoria_gremio = 0
empates = 0

while True:
    inter, gremio = map(int, input().split())

    if inter > gremio:
        vitoria_inter += 1
    elif gremio > inter:
        vitoria_gremio += 1
    elif inter == gremio:
        empates += 1

    print("Novo grenal (1-sim 2-nao)")
    grenal = int(input())

    if grenal == 1:
        grenais += 1
        continue
    else:
        break

# ESTÁTISTICAS #

print(f"{grenais+1} grenais")
print(f"Inter:{vitoria_inter}")
print(f"Gremio:{vitoria_gremio}")
print(f"Empates:{empates}")

if vitoria_inter > vitoria_gremio:
    print("Inter venceu mais")
elif vitoria_gremio > vitoria_inter:
    print("Gremio venceu mais")
else:
    ("Nao houve vencedor")
