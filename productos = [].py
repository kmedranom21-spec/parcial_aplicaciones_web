productos = []

while True:
    nombre = input("Ingrese el nombre del producto (o 'fin' para terminar): ")
    if nombre.lower() == "fin":
        break
    precio = float(input("Ingrese el precio del producto: "))
    productos.append({"nombre": nombre, "precio": precio})

def total_productos(lista):
    return len(lista)

def precio_promedio(lista):
    return sum(p["precio"] for p in lista) / len(lista)

def producto_mas_caro(lista):
    return max(lista, key=lambda p: p["precio"])

def producto_mas_barato(lista):
    return min(lista, key=lambda p: p["precio"])

print("\n--- Reporte Final ---")
print(f"Total de productos: {total_productos(productos)}")
print(f"Precio promedio: {precio_promedio(productos)}")
caro = producto_mas_caro(productos)
print(f"Producto más caro: {caro['nombre']} (${caro['precio']})")
barato = producto_mas_barato(productos)
print(f"Producto más barato: {barato['nombre']} (${barato['precio']})")

# Bonus: ordenar de mayor a menor precio
productos_ordenados = sorted(productos, key=lambda p: p["precio"], reverse=True)
print("\nProductos ordenados de mayor a menor precio:")
for p in productos_ordenados:
    print(f"{p['nombre']} - ${p['precio']}")