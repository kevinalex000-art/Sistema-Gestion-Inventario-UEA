# --- Definición de clases ---
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        self.info = (titulo, autor)  # tupla inmutable
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"{self.info[0]} por {self.info[1]} (Categoría: {self.categoria}, ISBN: {self.isbn})"


class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario
        self.libros_prestados = []  # lista de libros prestados

    def __str__(self):
        return f"Usuario: {self.nombre} (ID: {self.id_usuario})"


class Biblioteca:
    def __init__(self):
        self.libros = {}  # diccionario ISBN -> Libro
        self.usuarios = {}  # diccionario ID -> Usuario
        self.ids_registrados = set()  # conjunto de IDs únicos

    # --- Gestión de Libros ---
    def agregar_libro(self, libro):
        self.libros[libro.isbn] = libro
        print(f"Libro agregado: {libro}")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            eliminado = self.libros.pop(isbn)
            print(f"Libro eliminado: {eliminado}")
        else:
            print("ISBN no encontrado.")

    # --- Gestión de Usuarios ---
    def registrar_usuario(self, usuario):
        if usuario.id_usuario not in self.ids_registrados:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_registrados.add(usuario.id_usuario)
            print(f"Usuario registrado: {usuario}")
        else:
            print("ID de usuario ya existe.")

    def dar_baja_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            eliminado = self.usuarios.pop(id_usuario)
            self.ids_registrados.remove(id_usuario)
            print(f"Usuario dado de baja: {eliminado}")
        else:
            print("Usuario no encontrado.")

    # --- Préstamos ---
    def prestar_libro(self, id_usuario, isbn):
        if id_usuario in self.usuarios and isbn in self.libros:
            usuario = self.usuarios[id_usuario]
            libro = self.libros.pop(isbn)  # se quita de disponibles
            usuario.libros_prestados.append(libro)
            print(f"Libro prestado: {libro} a {usuario.nombre}")
        else:
            print("Usuario o libro no encontrado.")

    def devolver_libro(self, id_usuario, isbn):
        if id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]
            for libro in usuario.libros_prestados:
                if libro.isbn == isbn:
                    usuario.libros_prestados.remove(libro)
                    self.libros[isbn] = libro  # se devuelve a disponibles
                    print(f"Libro devuelto: {libro}")
                    return
            print("El usuario no tiene este libro prestado.")
        else:
            print("Usuario no encontrado.")

    # --- Búsquedas ---
    def buscar_por_titulo(self, titulo):
        return [libro for libro in self.libros.values() if libro.info[0].lower() == titulo.lower()]

    def buscar_por_autor(self, autor):
        return [libro for libro in self.libros.values() if libro.info[1].lower() == autor.lower()]

    def buscar_por_categoria(self, categoria):
        return [libro for libro in self.libros.values() if libro.categoria.lower() == categoria.lower()]

    # --- Listar préstamos ---
    def listar_libros_prestados(self, id_usuario):
        if id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]
            return usuario.libros_prestados
        else:
            print("Usuario no encontrado.")
            return []


# --- Bloque principal ---
if __name__ == "__main__":
    biblio = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien Años de Soledad", "Gabriel García Márquez", "Novela", "12345")
    libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", "Infantil", "67890")

    # Agregar libros
    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)

    # Registrar usuario
    usuario1 = Usuario("Ana", "U001")
    biblio.registrar_usuario(usuario1)

    # Prestar libro
    biblio.prestar_libro("U001", "12345")

    # Listar libros prestados
    print("Libros prestados a Ana:", biblio.listar_libros_prestados("U001"))

    # Devolver libro
    biblio.devolver_libro("U001", "12345")

    # Buscar por autor
    print("Libros de García Márquez:", biblio.buscar_por_autor("Gabriel García Márquez"))
