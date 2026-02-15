
numeros = []
cantidad = int(input("¿Cuántos números desea ingresar?: "))

for i in range(cantidad):
    numeros.append(int(input("Ingrese número: ")))

menores_15 = 0
mayores_50 = 0
entre_25_45 = 0

for num in numeros:
    if num < 15:
        menores_15 += 1
    if num > 50:
        mayores_50 += 1
    if 25 <= num <= 45:
        entre_25_45 += 1

print("Menores de 15:", menores_15)
print("Mayores de 50:", mayores_50)
print("Entre 25 y 45:", entre_25_45)
