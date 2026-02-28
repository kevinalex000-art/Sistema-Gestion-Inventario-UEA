# Sistema Avanzado de Gestión de Inventario (POO)

Este proyecto es una aplicación de consola desarrollada en Python para la gestión eficiente de inventarios en una tienda. El sistema permite realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) utilizando principios de Programación Orientada a Objetos y persistencia de datos en archivos JSON.

## Características Principales

* **Estructura POO**: Implementación de clases `Producto` e `Inventario` para una separación de responsabilidades clara.
* **Gestión con Colecciones**: Uso de diccionarios de Python para optimizar la búsqueda de productos por ID con una complejidad de tiempo $O(1)$.
* **Persistencia de Datos**: Almacenamiento automático en un archivo `.json`, permitiendo que los datos se mantengan después de cerrar el programa.
* **Interfaz Interactiva**: Menú de consola amigable con validaciones básicas de entrada.

## Requisitos del Sistema

* **Lenguaje**: Python 3.10 o superior.
* **IDE Recomendado**: PyCharm.

## Estructura de Clases

### Clase Producto
Representa un ítem individual en el inventario.
* **Atributos**: ID (único), Nombre, Cantidad, Precio.
* **Encapsulamiento**: Uso de decoradores `@property` para la gestión de atributos.

### Clase Inventario
Gestiona la colección de productos y la interacción con el sistema de archivos.
* **Métodos**: Añadir, eliminar, actualizar, buscar (por nombre) y mostrar listado completo.
* **Almacenamiento**: Funciones `guardar_en_archivo()` y `cargar_desde_archivo()`.

## Instalación y Ejecución

1. Clona este repositorio:
   ```bash
   git clone [https://github.com/TU_USUARIO/TU_REPOSITORIO.git](https://github.com/TU_USUARIO/TU_REPOSITORIO.git)