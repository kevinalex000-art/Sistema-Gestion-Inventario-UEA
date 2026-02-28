import json
import os


# --- CLASE PRODUCTO ---
class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self._id = id_producto
        self._nombre = nombre
        self._cantidad = cantidad
        self._precio = precio

    # Getters y Setters (Encapsulamiento)
    @property
    def id(self): return self._id

    @property
    def nombre(self): return self._nombre

    @property
    def cantidad(self): return self._cantidad

    @cantidad.setter
    def cantidad(self, valor): self._cantidad = valor

    @property
    def precio(self): return self._precio

    @precio.setter
    def precio(self, valor): self._precio = valor

    def to_dict(self):
        """Convierte el objeto a diccionario para serialización JSON."""
        return {
            "id": self._id,
            "nombre": self._nombre,
            "cantidad": self._cantidad,
            "precio": self._precio
        }

    def __str__(self):
        return f"ID: {self._id} | Nombre: {self._nombre:<15} | Stock: {self._cantidad:>4} | Precio: ${self._precio:>6.2f}"


# --- CLASE INVENTARIO ---
class Inventario:
    def __init__(self, archivo='data_inventario.json'):
        self.archivo = archivo
        # Colección: Diccionario {id: objeto_producto} para búsqueda O(1)
        self.productos = {}
        self.cargar_desde_archivo()

    def añadir_producto(self, producto):
        if producto.id in self.productos:
            print(f"\n[!] Error: El ID {producto.id} ya existe.")
        else:
            self.productos[producto.id] = producto
            self.guardar_en_archivo()
            print("\n[+] Producto añadido con éxito.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            self.guardar_en_archivo()
            print("\n[-] Producto eliminado.")
        else:
            print("\n[!] Error: Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            if cantidad is not None: self.productos[id_producto].cantidad = cantidad
            if precio is not None: self.productos[id_producto].precio = precio
            self.guardar_en_archivo()
            print("\n[*] Producto actualizado.")
        else:
            print("\n[!] Error: ID no encontrado.")

    def buscar_por_nombre(self, nombre):
        # Uso de listas por comprensión para filtrar por nombre
        encontrados = [p for p in self.productos.values() if nombre.lower() in p.nombre.lower()]
        if encontrados:
            print("\n--- Resultados de búsqueda ---")
            for p in encontrados: print(p)
        else:
            print("\n[!] No se encontraron productos con ese nombre.")

    def mostrar_todos(self):
        if not self.productos:
            print("\n[i] El inventario está vacío.")
        else:
            print("\n--- LISTADO COMPLETO DE PRODUCTOS ---")
            for p in self.productos.values():
                print(p)

    def guardar_en_archivo(self):
        """Persistencia de datos: Escritura en archivo JSON."""
        try:
            with open(self.archivo, 'w') as f:
                # Serialización: Objetos -> Diccionarios -> JSON
                datos_serializables = {id_p: p.to_dict() for id_p, p in self.productos.items()}
                json.dump(datos_serializables, f, indent=4)
        except Exception as e:
            print(f"Error al guardar: {e}")

    def cargar_desde_archivo(self):
        """Persistencia de datos: Lectura de archivo JSON."""
        if os.path.exists(self.archivo):
            try:
                with open(self.archivo, 'r') as f:
                    datos = json.load(f)
                    for d in datos.values():
                        # Deserialización: JSON -> Diccionarios -> Objetos Producto
                        p = Producto(d['id'], d['nombre'], d['cantidad'], d['precio'])
                        self.productos[p.id] = p
            except (json.JSONDecodeError, FileNotFoundError):
                self.productos = {}


# --- INTERFAZ DE USUARIO ---
def mostrar_menu():
    inv = Inventario()
    while True:
        print("\n" + "=" * 40)
        print("  SISTEMA DE GESTIÓN DE INVENTARIO UEA")
        print("=" * 40)
        print("1. Añadir Producto")
        print("2. Eliminar Producto")
        print("3. Actualizar Producto")
        print("4. Buscar Producto por Nombre")
        print("5. Mostrar Todo el Inventario")
        print("6. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            try:
                id_p = input("ID único: ")
                nom = input("Nombre: ")
                cant = int(input("Cantidad (Entero): "))
                prec = float(input("Precio (Decimal): "))
                inv.añadir_producto(Producto(id_p, nom, cant, prec))
            except ValueError:
                print("[!] Error: Cantidad o Precio deben ser numéricos.")

        elif opcion == "2":
            id_p = input("Ingrese ID del producto a eliminar: ")
            inv.eliminar_producto(id_p)

        elif opcion == "3":
            id_p = input("Ingrese ID del producto: ")
            print("(Deje en blanco si no desea modificar el campo)")
            c = input("Nueva cantidad: ")
            p = input("Nuevo precio: ")
            inv.actualizar_producto(id_p,
                                    int(c) if c else None,
                                    float(p) if p else None)

        elif opcion == "4":
            nom = input("Nombre a buscar: ")
            inv.buscar_por_nombre(nom)

        elif opcion == "5":
            inv.mostrar_todos()

        elif opcion == "6":
            print("\nCerrando sistema... ¡Buen día!")
            break
        else:
            print("\n[!] Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    mostrar_menu()