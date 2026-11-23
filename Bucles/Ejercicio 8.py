n = int(input("Introduce la altura del triángulo: "))
for i in range(1, n, 2):
    for p in range(i, 0, -2):
        print(p, end=" ")   
    print() 