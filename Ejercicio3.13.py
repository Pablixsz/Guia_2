

mayor = None

while True:
    numero = int(input("Ingrese un número (-99 para terminar): "))

    if numero == -99:
        break

    if numero < 0:
        print("Se ingresó un número negativo.")

    if mayor is None or numero > mayor:
        mayor = numero

print("El número mayor fue:", mayor)
