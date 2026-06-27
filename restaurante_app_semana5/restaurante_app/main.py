# Importamos lo que necesitamos de las carpetas modelos y servicios
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.cliente import Cliente

def main():
    # Creamos el restaurante
    mi_restaurante = Restaurante("Gourmet Central")
    print("--- Cargando sistema del restaurante ---\n")

    # Creamos los productos solicitados
    prod1 = Producto("Lasaña Artesanal", 12.50, 25, True)
    prod2 = Producto("Jugo de Maracuyá", 3.75, 0, False)

    # Creamos las clientas solicitadas
    cli1 = Cliente("Emilia Cedeño", 5, True)
    cli2 = Cliente("Jennifer Morales", 12, False)

    # Guardamos todo dentro de las listas del restaurante
    mi_restaurante.agregar_producto(prod1)
    mi_restaurante.agregar_producto(prod2)
    
    mi_restaurante.agregar_cliente(cli1)
    mi_restaurante.agregar_cliente(cli2)

    # Imprimimos el reporte final para revisar que todo funcione
    mi_restaurante.mostrar_datos()

if __name__ == "__main__":
    main() 