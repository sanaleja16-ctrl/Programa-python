#* Nombre Del Estudiante: Sandra Milena Coronado Garcia 
#* Grupo: 213022A_2201
#* Programa: Ingenieria De Sistemas
#* Codigo Fuente: propio

menu = [
    ("1", "Perros Sencillo", "Comida", 8000),        
    ("2", "Perro Americano", "Comida", 12000),
    ("3", "Gaseosa Pequeña", "Bebida", 5000),
    ("4", "Gaseosa Grande", "Bebida", 8000),
    ("5", "Dulces", "Dulces", 3000),
    ("6", "Nachos", "Comida", 7000),
    ("7", "Hamburguesa", "Comida", 20000),
    ("8", "Agua", "Bebida", 2000)
]

umbral = 5000
categoria_objetivo = "Comida"

def buscar_categoria(codigo):
    """Busca la categoría de un producto por su código"""
    for producto in menu:
        if producto[0] == codigo:
            return producto[2]
    return None

def calcular_preciofinal(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral:
        descuento = int(precio * 0.15)
        return precio - descuento
    return precio

def mostrar_menu():
    print("\n*****************MENÚ DEL RESTAURANTE*****************")
    print(f"{'Código':<6} {'Nombre':<20} {'Categoría':<12} {'Precio':<14} {'Final':<14} {'Desc.'}")
    for producto in menu:
        codigo, nombre, categoria, precio_base = producto
        precio_final = calcular_preciofinal(categoria, precio_base)
        descuento_aplicado = "*15% DESC" if categoria == categoria_objetivo and precio_base > umbral else "-"
        precio_final_str = f"${precio_final}"
        print(f"{codigo:<6} {nombre:<20} {categoria:<12} ${precio_base:<14} {precio_final_str:<14} {descuento_aplicado}")
    print("="*80)

def buscar_precio(codigo):
    for producto in menu:
        if producto[0] == codigo:
            return producto[3], producto[1]
    return None

def menu_cine():
    total_venta = 0

    while True:
        print("\n--- OPCIONES ---")
        print("1. Comprar productos")
        print("2. Mostrar total y salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_menu()
            codigo = input("Ingrese el número del producto: ")
            precio, nombre = buscar_precio(codigo)

            if precio is None:
                print("Producto no válido. Intente de nuevo.")
                continue

            cantidad_texto = input("Cantidad a comprar: ")
            if not cantidad_texto.isdigit() or int(cantidad_texto) <= 0:
                print("Cantidad no válida. Debe ser un número mayor que cero.")
                continue

            cantidad = int(cantidad_texto)
            precio_final = calcular_preciofinal(buscar_categoria(codigo), precio)
            subtotal = precio_final * cantidad
            total_venta += subtotal
            print(f"Agregó {cantidad} x {nombre}. Subtotal: ${subtotal}")
            print(f"Total acumulado: ${total_venta}")

        elif opcion == "2":
            print(f"\nTotal de la venta: ${total_venta}")
            print("Gracias por su compra.")
            break

        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu_cine()

    