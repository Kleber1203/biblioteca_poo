from modelos.libro import Libro

def gestionar_libros():
    libro1 = Libro("Python Básico", "Juan Pérez")
    libro1.mostrar_info()
    del libro1
