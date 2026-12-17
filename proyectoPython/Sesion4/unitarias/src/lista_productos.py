# Ejercicio de lista de productos

# lista de productos seteados que cuenta la tienda en inventario
productos = [
    {"nombre": "Bujias", "precio": 200, "disponible": True},
    {"nombre": "Filtro de aire", "precio": 180, "disponible": False},
    {"nombre": "Frenos de disco", "precio": 350, "disponible": True},
]


def main():
    # Impresion de los productos disponibles en el inventario
    print("Productos disponibles")

    for producto in productos:
        if producto["disponible"]:
            print(f'{producto["nombre"]} - ${producto["precio"]}')

    # Calculo del costo de 2 unidades considerando el primer producto
    cantidad = 2  # Valor seteado a modo de prueba
    producto1 = productos[0]
    costo_total = producto1["precio"] * cantidad
    print(f"Costo total de {cantidad} x {producto1['nombre']}: ${costo_total}")


if __name__ == "__main__":
    main()
