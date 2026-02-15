
n = int(input("Número de alumnos: "))
c = int(input("Número de notas por alumno: "))

for i in range(n):
    suma = 0
    print(f"\nAlumno {i+1}")

    for j in range(c):
        nota = float(input("Ingrese nota: "))
        suma += nota

    media = suma / c
    print("Media del alumno:", media)
