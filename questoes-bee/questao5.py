from math import ceil

n = int(input())

for c in range(n):
    a,b,c = map(float, input().split())
    num = [a,b,c]
    mp = (a*2 + b*3 + c*5) / 10
    print(f'{mp:.1f}')
