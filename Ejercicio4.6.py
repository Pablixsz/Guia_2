
dia = int(input("Día: "))
mes = int(input("Mes: "))
anio = int(input("Año: "))

dias_mes = [31,28,31,30,31,30,31,31,30,31,30,31]

if mes < 1 or mes > 12:
    print("Mes inválido")
elif dia < 1 or dia > dias_mes[mes-1]:
    print("Día inválido")
else:
    dia += 1
    if dia > dias_mes[mes-1]:
        dia = 1
        mes += 1
        if mes > 12:
            mes = 1
            anio += 1

    print("Fecha siguiente:", dia, "/", mes, "/", anio)
