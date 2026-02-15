import math

#A

NumberAngle = float(input("Ingrese el numero del angulo: "))
if NumberAngle == 90 :
    print("El angulo es un angulo recto")
else:
    print("El angulo no es un angulo recto")

#B

Temperatura = float(input("Ingrese el valor de la temperatura en la que se encuentra: "))
if Temperatura == 100 :
    print("Esta por encima del punto de ebullicion del agua")
else:
    print("Esta por debajo del punto de ebullicion del agua")

#C
#D

#E

Distancia = float(input("Ingrese la distancia recorrida: "))
velocidad = float(input("Ingrese la velocidad a la que iba: "))
if Distancia >= 20 and Distancia <= 35 :
    Tiempo = Distancia / velocidad
    print("Su Tiempo fue de: ", Tiempo, "segundos")
else:
    print("ERROR")