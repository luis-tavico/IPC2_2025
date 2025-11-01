from MaterialBiblioteca import MaterialBiblioteca

class LibroFisico(MaterialBiblioteca):
    def __init__(self, titulo, autor, ejemplar):
        super().__init__(titulo, autor)
        self._ejemplar = ejemplar
        self._diasPrestamo = 7

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Ejemplar #: {self._ejemplar}")
        print(f"Días de préstamo: {self._diasPrestamo}")