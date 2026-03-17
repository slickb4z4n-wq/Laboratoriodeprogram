import os
os.system("cls") 


nombre = input("Ingrese su nombre: ")
edad = int(input("Dame tu edad:"))
residencia = input("Dame tu residencia:")

añousuario = 2026-edad

print("Hola", nombre, "tienes", edad, "años y vives en", residencia)

print(añousuario)


if edad >= 18:
    print("Es mayor de edad")
    
    if edad % 5 == 0:
        print("Es multiplo por 5")


