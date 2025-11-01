from MaterialBiblioteca import MaterialBiblioteca

class LibroDigital(MaterialBiblioteca):
    def __init__(self, titulo, autor, tamanoArchivo):
        super().__init__(titulo, autor)
        self._tamanoArchivo = tamanoArchivo
        self._diasPrestamo = 3

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Tamaño del archivo: {self._tamanoArchivo} MB")
        print(f"Días de préstamo: {self._diasPrestamo}")