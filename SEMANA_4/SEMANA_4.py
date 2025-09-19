def ejer1():
    edad = int(input("Ingrese su edad: "))

    if edad < 18:
        print("Menor de edad.")
    else:
        if edad <= 64:
            print("Adulto.")
        else:
            print("Adulto Mayor.")

def ejer2():
    an = int(input("Ingrese un año: "))

    if ((an % 4 == 0) and (an % 100 != 0)) or (an % 400 == 0):
        print("El año ingresado es bisiesto")
    else:
        print("El año ingresado no es bisiesto")

    if (an % 2 == 0):
        print ("El año es par")
    else:
        print("El año es impar")

def ejer3():
    monto_soles = float(input("Ingrese el monto en soles: "))

    print("\n1. Dolares\n2. Euros")

    opcion = int(input("Ingresar la opcion de su preferencia: "))

    match opcion:
        case 1: 
            print("Dolares : ", round((monto_soles/3.75),2))
        case 2:
            print("Euros: ", monto_soles/4.05)
        case _:
            print("Opcion incorrecta.")

import math

def ejer4():
    print("\n1. Area Cuadrado\n2. Area Rectangulo\n3. Area triangulo\n4. Area Circulo")

    opcion = int(input("Ingresar el metodo de su preferencia: "))

    match opcion:
        case 1:
            lado = int(input("Ingresar el lado de el cuadrado: "))
            print("El area del cuadrado es: ", (lado*lado))
        case 2:
            ancho = int(input("Ingrese el ancho del rectangulo: "))
            largo = int(input("Ingrese el largo del rectangulo: "))
            print("El area del rectangulo es: ", (ancho*largo))
        case 3:
            bse = float(input("ingresar la base del triangulo: "))
            altura = float(input("Ingresar la altura del triangulo: "))
            print("El area del triangulo: ", round(((bse*altura)/2),1))
        case 4:
            radio = float(input("Ingresar el radio del circulo: "))
            print("El area del circulo es: ", round((math.pi * radio**2),2))
        case _:
            print("Opcion no valida.")

ejer4()





