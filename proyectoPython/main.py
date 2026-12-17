# Programa principal del sistema de inventario automotriz

from Sesion4.unitarias.src.lista_productos import productos, main as mostrar_productos
from Sesion4.unitarias.src.tienda import Tienda


class ProveedorInventario:
    """Proveedor de precios que lee la lista de productos del inventario."""

    def __init__(self, productos: list[dict]):
        self._precios = {p["nombre"]: p["precio"] for p in productos}

    def precio_de(self, producto: str) -> float:
        return self._precios[producto]


def run():
    mostrar_productos()

    print("\nTotal con IVA")
    tienda = Tienda(ProveedorInventario(productos))
    for nombre, cantidad in [("Bujias", 2), ("Frenos de disco", 1)]:
        total = tienda.total_con_iva(nombre, cantidad)
        print(f"{cantidad} x {nombre}: ${total:.2f}")


if __name__ == "__main__":
    run()
    input("\nPresiona Enter para salir...")
