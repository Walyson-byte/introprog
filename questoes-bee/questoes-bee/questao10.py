while True:
    n = int(input(''))

    if n == 0:
        break

    for c in range(1,n+1):
        if c == n:
            print(c,end="")
        else:
            print(c, end=" ")
    print()
