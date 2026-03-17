import os
os.system("cls") 

n1 =float(input("Ingrese primer valor: "))
n2 =float(input("Ingrese segundo valor: "))

operador = input("Escriba el operador que desea usar: suma, resta, multiplicacion, division: ")

if operador == "suma":
    resultado = n1 + n2
elif operador == "resta":
    resultado = n1 - n2
elif operador == "multiplicacion":
    resultado = n1 * n2
elif operador == "division":
    if n2 != 0:
        resultado = n1 / n2
    else:
        resultado = "Error: No se puede dividir por cero"

print(f"El resultado de la {operador} es: {resultado}")