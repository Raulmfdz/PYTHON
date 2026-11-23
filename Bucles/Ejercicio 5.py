cantidad = float(input("Cuanto quieres invertir: "))
interes = float(input("Cual es el interes: "))
años = int(input("Duranre cuantos años: "))
capital_obtenido = 0
capital_final = 0
for i in range(1,años+1):
    capital_obtenido = cantidad*(interes/100)*i
    capital_final = cantidad + capital_obtenido
    print(f"El capital obtenido en el año {i} es de {capital_obtenido} y la capital total es de {capital_final}")