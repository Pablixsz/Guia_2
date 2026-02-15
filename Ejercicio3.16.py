
precio = float(input("Precio del artículo: "))
cantidad = int(input("Cantidad: "))

subtotal = precio * cantidad
iva = subtotal * 0.15
total = subtotal + iva

if total > 1000:
    descuento = total * 0.05
    total -= descuento

print("Total a pagar:", total)
