class Cliente:
    # Atributos del cliente con tipado sencillo
    def __init__(self, nombre: str, mesa: int, frecuente: bool):
        self.nombre = nombre
        self.mesa = mesa
        self.frecuente = frecuente

    # Para imprimir los datos del cliente de forma limpia
    def __str__(self) -> str:
        tipo = "Cliente Frecuente" if self.frecuente else "Cliente Regular"
        return f"{self.nombre} en Mesa {self.mesa} ({tipo})"
    