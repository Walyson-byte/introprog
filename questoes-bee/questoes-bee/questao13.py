n = int(input())

for _ in range(n):
    str1, str2 = input().split()
    
    resultado = ""
    i = 0
    tam1 = len(str1)
    tam2 = len(str2)

    
    while i < tam1 and i < tam2:
        resultado = resultado + str1[i]
        resultado = resultado + str2[i]
        i = i + 1

        
    while i < tam1:
        resultado = resultado + str1[i]
        i = i + 1
        

    while i < tam2:
        resultado = resultado + str2[i]
        i = i + 1
        
    print(resultado)
