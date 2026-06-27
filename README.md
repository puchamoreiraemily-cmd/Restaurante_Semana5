# Tarea Semana 5 - Sistema de un Restaurante en POO

**Nombre:** Emily Pucha  
**Carrera:** Tecnologías de la Información  
**Asignatura:** Programación Orientada a Objetos  

## Sobre el proyecto
Este programa es un sistema básico para gestionar un restaurante usando programación orientada a objetos en Python. Lo estructuré de forma modular separando el código en carpetas independientes para que sea limpio y ordenado, tal como nos explicó el profesor en la clase de la biblioteca.

El sistema registra productos (platos y bebidas) y también maneja los clientes que van llegando a las mesas.

## Estructura de carpetas
Organicé los archivos en este orden dentro de la carpeta principal:

- **`modelos/`**: Aquí guardo las clases con los datos principales.
  - `__init__.py`: Archivo vacío obligatorio para que Python reconozca el módulo.
  - `producto.py`: Clase para definir los platos, precios y si hay stock.
  - `cliente.py`: Clase para registrar el nombre de la persona, su mesa y si es frecuente.
- **`servicios/`**: Maneja la lógica del negocio.
  - `__init__.py`: Archivo vacío obligatorio.
  - `restaurante.py`: Aquí se crean las listas que guardan los productos y clientes para luego imprimir el reporte final.
- **`main.py`**: Es el archivo que arranca todo afuera. Aquí importo los módulos, creo los objetos de prueba (como la lasaña y los datos de las clientas Emilia y Jennifer) y ejecuto el sistema.

## Tipos de datos que utilicé
Para cumplir con la rúbrica del deber, apliqué los siguientes tipos de datos:
- `str`: Para los nombres (del restaurante, los platos y las personas).
- `int`: Para números enteros como el número de mesa y la cantidad de stock.
- `float`: Para los decimales en los precios de la comida.
- `bool`: Para estados lógicos de verdadero o falso (saber si un plato está disponible o si el cliente es frecuente).
- `list`: Tipo compuesto para crear las colecciones donde se almacena toda la información junta.

## Conclusión y Reflexión
Trabajar de forma modular dividiendo el código en carpetas facilita bastante entender cómo se conectan las diferentes partes de un programa. Al usar nombres claros y descriptivos en las variables siguiendo las buenas prácticas de Python, el código se vuelve súper legible. Además, el uso de listas dentro de la clase principal permite agrupar y manejar múltiples objetos de manera mucho más organizada y eficiente.