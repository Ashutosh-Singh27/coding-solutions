# cook your dish here
t = int(input())
for _ in range(t):
    x, y, a, b = map(int, input().split())
    chef = x * b      # proportional to x/a
    chefina = y * a   # proportional to y/b
    if chef < chefina:
        print("Chef")
    elif chef > chefina:
        print("Chefina")
    else:
        print("Both")