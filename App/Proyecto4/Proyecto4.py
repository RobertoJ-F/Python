print("===\n GESTOR DE INVENTARIO GAMER 1.0 \n===")

categorias_oficiales = ("Consolas", "Accesorios", "Videojuegos")
print(f"Categorías oficiales del sistema: {categorias_oficiales}\n")

productos = ["PlayStation5", "DualSense", "Zelda Tears of the Kingdom"]

precios = {
    "PlayStation5": 500,
    "DualSense": 75,
    "Zelda Tears of the Kingdom": 70
}
stock = {
    "PlayStation5": 4, 
    "DualSense": 0, 
    "Zelda Tears of the Kingdom": 12
}

print(f"Precios oficiales del sistema: {precios}\n")

print(f"Catálogo actual ({len(productos)} productos): {productos}\n")

print(" ---AGREGAR NUEVOS PRODUCTOS ---")
nuevo_producto = input("Ingrese el nombre del nuevo producto: ")
nuevo_precio = float(input("Ingrese el precio del nuevo producto: "))
nuevo_stock = int(input("Ingrese la cantidad de stock del nuevo producto: ")) 

productos.append(nuevo_producto)

precios[nuevo_producto] = nuevo_precio
stock[nuevo_producto] = nuevo_stock

print("\n ---CONSULTA DE DISPONIBILIDAD---")
print(f"Lista actualizada: {productos}")
consulta = input("Ingrese el nombre del producto a consultar: ")

existe_en_catalogo = consulta in productos

precio_producto = precios.get(consulta, 0.0)
cantidad_producto = stock.get(consulta, 0)

hay_stock = cantidad_producto > 0

print("\n===\n         REPORTE DEL PRODUCTO\n===")
print(f"Producto consultado: {consulta}")
print(f"¿Existe en el catálogo?: {existe_en_catalogo}")
print(f"Precio unitario: ${precio_producto}")
print(f"Unidades en bodega: {cantidad_producto}")
print(f"¿Disponible para venta inmediata?: {hay_stock}")
print(f"Categoría asignada (desde tupla): {categorias_oficiales[1]}")

