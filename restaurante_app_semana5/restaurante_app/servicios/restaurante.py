from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre: str):
        self.nombre = nombre
        # Listas como tipo compuesto para guardar los objetos
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    # Métodos sencillos para ir agregando elementos a las listas
    def agregar_producto(self, producto: Producto):
        self.productos.append(producto)
        print(f"-> Producto '{producto.nombre}' guardado.")

    def agregar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)
        print(f"-> Cliente '{cliente.nombre}' registrado.")

    # Este método recorre las listas y muestra el reporte final
    def mostrar_datos(self):
        print("\n-------------------------------------------")
        print(f"      REPORTE DE: {self.nombre}")
        print("-------------------------------------------")
        
        print("\n--- Lista de Productos ---")
        for p in self.productos:
            print(p)

        print("\n--- Clientes Actuales ---")
        for c in self.clientes:
            print(c)
        print("-------------------------------------------\n")