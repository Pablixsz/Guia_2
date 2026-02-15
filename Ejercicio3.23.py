
pares = 0
suma_impares = 0
contador_impares = 0

for i in range(10):
    numero = int(input("Ingrese número: "))

    if numero % 2 == 0:
        pares += 1
    else:
        suma_impares += numero
        contador_impares += 1

if contador_impares > 0:
    media_impares = suma_impares / contador_impares
else:
    media_impares = 0

print("Cantidad de pares:", pares)
print("Media de impares:", media_impares)
