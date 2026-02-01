class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        print(f"[INIT] Libro '{self.titulo}' creado")

    def mostrar_info(self):
        print(f"Título: {self.titulo} | Autor: {self.autor}")

    def __del__(self):
        print(f"[DEL] Libro '{self.titulo}' eliminado")
