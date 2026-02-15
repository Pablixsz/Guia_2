
contador_positivos = 0

for i in range(500):
    numero = int(input(f"Ingrese número {i+1}: "))
    if numero > 0:
        contador_positivos += 1

print("Cantidad de positivos:", contador_positivos)
