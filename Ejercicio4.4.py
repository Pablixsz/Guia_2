import math

UserNumber = float(input("Ingrese un numero: "))
if UserNumber >= 0 :
    raiz = math.sqrt(UserNumber)
    print("La raiz del numero: ", UserNumber, "es: ", raiz)
elif UserNumber < 0 :
    print("MATH ERROR")