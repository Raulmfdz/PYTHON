numero = int(input("Introduce un numero entero: "))
divisor = 0
for i in range(1, numero + 1):
    if numero % i == 0:
        divisor += 1
if divisor <= 2:
    print(f"El número entero {numero} es primo.")
else:
    print(f"El número entero {numero} no es primo.")