from random import choice

palavras = [
    "carro","livro","porta","papel","garfo",
    "prato","roupa","cinto","blusa","meias",
    "bolsa","chave","carta","caixa","papai",
    "manga","primo","amigo","leite","arroz",
    "massa","carne","fruta","manga","bacon",
    "pizza","aluno","prova","tarde","noite",
    "horas","tempo","chuva","vento","mundo",
    "coisa","gente","lugar","praia","campo",
    "verde","feliz","forte","comer","beber",
    "aulas","festa","jogar","andar","sonho"
]

palavra_secreta = choice(palavras)
tentativas = 6

print("-=-=- \033[1;33mJOGO DO TERMO\033[m -=-=-")
print("De acordo com as regras do jogo, você possui apenas \33[1m6 tentativas\033[m\n")

for c in range(1, tentativas + 1):
    print(f"Você ainda tem \033[1m{tentativas} tentativas\033[m")
    chute = input("Palpite: ").lower().strip()
    while len(chute) != len(palavra_secreta):
        chute = input("Dê um palpite que possua 5 letras: ").lower().strip()

    resultado = ""

    for i in range(len(palavra_secreta)):
        if chute[i] == palavra_secreta[i]:
            resultado += f"\033[1;30;42m{chute[i]}\033[m"
        elif chute[i] in palavra_secreta:
            resultado += f"\033[1;30;43m{chute[i]}\033[m"
        else:
            resultado += f"\033[7m{chute[i]}\033[m"

    print(f"{resultado}\n")
    tentativas -= 1
    if chute == palavra_secreta:
        print("\033[1;32mVocê venceu, PARABÉNS!\033[m")
        break
    if tentativas == 0:
        print("\033[1;31mAcabou suas tentativas, infelizmente não foi dessa vez. Mas, muito obrigado por jogar o nosso jogo!\033[m")
        break
