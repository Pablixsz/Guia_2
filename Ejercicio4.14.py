
piso_actual = int(input("Piso actual: "))
piso_destino = int(input("Piso destino: "))

if piso_actual == piso_destino:
    print("El ascensor ya está en ese piso")
elif piso_destino > piso_actual:
    print("El ascensor sube")
else:
    print("El ascensor baja")
