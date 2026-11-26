contraseña = "contraseña"
x = 0
while x == 0:
    contraseña = input("Introduce la contraseña: ")
    if contraseña == contraseña:
        print("Contraseña correcta")
        x += 1
    else:
        print("Contraseña incorrecta pruebe otra vez")