
cantidad = int(input("Cantidad de alumnos: "))

menos_40 = 0
entre_40_50 = 0
entre_50_60 = 0
mas_60 = 0

for i in range(cantidad):
    peso = float(input("Ingrese peso: "))

    if peso < 40:
        menos_40 += 1
    elif 40 <= peso <= 50:
        entre_40_50 += 1
    elif 50 < peso < 60:
        entre_50_60 += 1
    else:
        mas_60 += 1

print("Menos de 40kg:", menos_40)
print("Entre 40 y 50kg:", entre_40_50)
print("Entre 50 y 60kg:", entre_50_60)
print("Más de 60kg:", mas_60)
