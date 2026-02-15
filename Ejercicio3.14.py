

suma = 0
producto = 1

for i in range(20, 401):
    if i % 2 == 0:
        suma += i
        producto *= i

print("Suma:", suma)
print("Producto:", producto)
