NumberOne = float(input("Ingrese un numero: "))
NumberTwo = float(input("Ingrese un numero: "))

if NumberOne > NumberTwo :
    print("El primer numero es mayor que el segundo")
elif NumberTwo > NumberOne :
    print("El segundo numero es mayor que el primero")
elif NumberOne == NumberTwo :
    print("Ambos numeros son iguales")
else:
    print("ERROR")
