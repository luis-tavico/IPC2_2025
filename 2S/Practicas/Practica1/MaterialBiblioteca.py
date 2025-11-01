import random
import string

class MaterialBiblioteca:
    def __init__(self, titulo, autor):
        self._titulo = titulo
        self._autor = autor
        self._codigo = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        self._prestado = False

    def prestar(self):
        if not self._prestado:
            self._prestado = True
            print("Material prestado con éxito.")
        else:
            print("El material ya está prestado.")

    def devolver(self):
        if self._prestado:
            self._prestado = False
            print("Material devuelto con éxito.")
        else:
            print("El material no estaba prestado.")

    def mostrar_informacion(self):
        print(f"Título: {self._titulo}")
        print(f"Autor: {self._autor}")
        print(f"Código: {self._codigo}")
        print(f"Estado: {'Prestado' if self._prestado else 'Disponible'}")