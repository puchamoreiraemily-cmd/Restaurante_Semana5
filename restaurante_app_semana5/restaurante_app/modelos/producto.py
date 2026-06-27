class Producto:
    # Constructor con los tipos de datos básicos (str, float, int, bool)
    def __init__(self, nombre: str, precio: float, stock: int, disponible: bool):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.disponible = disponible

    # Para mostrar el producto como texto normal y ordenado
    def __str__(self) -> str:
        if self.disponible:
            estado = "Disponible"
        else:
            estado = "Agotado"
            
        return f"{self.nombre} (${self.precio}) - Stock: {self.stock} - [{estado}]"