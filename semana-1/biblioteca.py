# Orden de campos (no cambia nunca): título, editorial, autor, género, año
def mostrar_biblioteca(almacen):
    for libro in almacen:
        print("Titulo:",libro[0], "/", "Editorial:", libro[1], "/", "Autor:", libro[2], "/", "Categoria:", libro[3], "/", "Año:", libro[4])

biblioteca = [
    ["Pedro Páramo", "Fondo de Cultura Económica", "Juan Rulfo", "Novela", 1955],
    ["Cien años de soledad", "Sudamericana", "Gabriel García Márquez", "Novela", 1967],
    ["Como agua para chocolate", "Planeta", "Laura Esquivel", "Novela", 1989],
    ["Juego de tronos", "Gigamesh", "George R. R. Martin", "Fantasia", 1996],
    ["La espada del destino", "Alamut", "Andrzej Sapkowski", "Fantasia", 1992],
    ["Nacidos de la bruma: El imperio final", "Nova", "Brandon Sanderson", "Fantasia", 2006],
    ["Dune", "Debolsillo", "Frank Herbert", "Ciencia ficcion", 1965],
    ["One Piece", "Panini", "Eiichiro Oda", "Manga", 1997],
    ["Sangre de elfos", "Alamut", "Andrzej Sapkowski", "Fantasia", 1994],
]
mostrar_biblioteca(biblioteca)         

libros_clasicos = [biblioteca[0], biblioteca[2]]
print("Se mostraran 2 libros:") 
mostrar_biblioteca(libros_clasicos)

def agregar_libros(almacen):
    titulo = input("Titulo: ")
    editorial  = input("Editorial: ")
    autor = input("Escritor: ")
    categoria = input("Genero: ") 
    año = int(input("Fecha de lanzamiento: "))
    libro_nuevo = [titulo,editorial,autor,categoria,año]
    almacen.append(libro_nuevo)
agregar_libros(biblioteca)
mostrar_biblioteca(biblioteca)