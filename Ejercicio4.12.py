
anio = int(input("Ingrese año: "))

if (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0):
    print("Es año bisiesto")
else:
    print("No es año bisiesto")
