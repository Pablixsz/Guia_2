
angulo = float(input("Ingrese el ángulo: "))

if angulo < 90:
    print("Ángulo agudo")
elif angulo == 90:
    print("Ángulo recto")
elif 90 < angulo < 180:
    print("Ángulo obtuso")
elif angulo == 180:
    print("Ángulo llano")
else:
    print("Ángulo inválido")
