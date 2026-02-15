
RESULTADO = "Resultado:"

num1 = float(input("Ingrese primer número: "))
num2 = float(input("Ingrese segundo número: "))

print("1. Suma")
print("2. Resta")
print("3. Multiplicación")
print("4. División")

opcion = int(input("Seleccione opción: "))

if opcion == 1:
    print(RESULTADO, num1 + num2)
elif opcion == 2:
    print(RESULTADO, num1 - num2)
elif opcion == 3:
    print(RESULTADO, num1 * num2)
elif opcion == 4:
    if num2 != 0:
        print(RESULTADO, num1 / num2)
    else:
        print("No se puede dividir entre cero")
else:
    print("Opción inválida")
