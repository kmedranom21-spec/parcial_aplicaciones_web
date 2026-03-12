numero = int(input("Ingrese un número entero positivo: "))

tabla_mas_larga = 0
numero_tabla_mas_larga = 0

for i in range(1, numero + 1):
    print(f"\nTabla del {i}:")
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    if j > tabla_mas_larga:
        tabla_mas_larga = j
        numero_tabla_mas_larga = i

print(f"\nLa tabla más larga generada fue la del número {numero_tabla_mas_larga} con {tabla_mas_larga} elementos.")
