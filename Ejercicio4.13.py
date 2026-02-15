
dia = int(input("Día: "))
mes = int(input("Mes: "))
anio = int(input("Año: "))

# Determinar si es bisiesto
bisiesto = False
if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
    bisiesto = True

dias_mes = [31,29 if bisiesto else 28,31,30,31,30,31,31,30,31,30,31]

if 1 <= mes <= 12:
    if 1 <= dia <= dias_mes[mes-1]:
        print("Fecha válida")
    else:
        print("Día inválido")
else:
    print("Mes inválido")
