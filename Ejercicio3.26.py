
suma = 0

with open("numeros.txt", "r") as archivo:
    for linea in archivo:
        numero = float(linea.strip())
        if numero > 0:
            suma += numero

print("Suma de positivos:", suma)
