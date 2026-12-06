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
#mostrar_biblioteca(biblioteca)         

#libros_clasicos = [biblioteca[0], biblioteca[2]]
#print("Se mostraran 2 libros:") 
#mostrar_biblioteca(libros_clasicos)

def agregar_libros(almacen):
    titulo = input("Titulo: ")
    editorial  = input("Editorial: ")
    autor = input("Escritor: ")
    categoria = input("Genero: ") 
    año = int(input("Fecha de lanzamiento: "))
    libro_nuevo = [titulo,editorial,autor,categoria,año]
    almacen.append(libro_nuevo)
def buscar_libros(almacen):  
    palabra = input("Buscador de libros: ").strip().lower()
    resultados = []
    for libro in almacen:
        if palabra in libro[0].lower() or palabra in libro[1].lower() or palabra in libro[2].lower() or palabra in libro[3].lower():
            resultados.append(libro)
    mostrar_biblioteca(resultados)
    if not resultados:
            print("No hay registro de libros en el almacen con esas caracteriticas")
def actualizar_libros(almacen):
    titulo = input("Actualizar libro: ").strip().lower()
    for libro in almacen:
        if titulo == libro[0].lower():
            libro[4] = int(input("Escribe el año nuevo: "))
def eliminar_libro(almacen):
    titulo = input("Libro a eliminar: ").strip().lower()
    for libro in almacen:
        if titulo == libro[0].lower():
            almacen.remove(libro)
            break         


#agregar_libros(biblioteca)
#mostrar_biblioteca(biblioteca)

while True:
    print("1 Almacen de libros / 2 Guardar libro nuevo / 3 Filtro de busqueda / 4 Actualizar libros / 5 Eliminar libros / 6 Salir")
    opcion =  input("Opcion: ").strip().lower()
    if opcion == "1":
        mostrar_biblioteca(biblioteca) 
    elif opcion == "2":
        agregar_libros(biblioteca)
    elif opcion== "3":
        buscar_libros(biblioteca)  
    elif opcion == "4":
        actualizar_libros(biblioteca)
    elif opcion == "5":
        eliminar_libro(biblioteca)  
    elif opcion == "6":
        print("Sesion cerrada")
        break
    else:
        print("Seleccione el apartado correspondiente")


