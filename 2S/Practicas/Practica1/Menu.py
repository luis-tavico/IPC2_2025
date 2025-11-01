from LibroFisico import LibroFisico
from LibroDigital import LibroDigital

if __name__ == "__main__":
    libros = []

    while True:
        print("\n===== MENÚ BIBLIOTECA =====")
        print("1. Registrar nuevo material")
        print("2. Gestionar préstamo")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            print("\n--- Registro de Material ---")
            tipo = input("¿Libro físico o digital? (f/d): ").lower()
            titulo = input("Título: ")
            autor = input("Autor: ")

            if tipo == "f":
                ejemplar = input("Número de ejemplar: ")
                libro = LibroFisico(titulo, autor, ejemplar)
            elif tipo == "d":
                tamano = input("Tamaño del archivo (MB): ")
                libro = LibroDigital(titulo, autor, tamano)
            else:
                print("Tipo no válido.")
                continue

            libros.append(libro)
            print("Material registrado exitosamente.")

        elif opcion == "2":
            if not libros:
                print("No hay materiales registrados.")
                continue

            print("\n--- Lista de Materiales ---")
            for i, libro in enumerate(libros):
                print(f"{i+1}. {libro._titulo} ({'Prestado' if libro._prestado else 'Disponible'})")

            idx = int(input("Seleccione el material por número: ")) - 1
            if idx < 0 or idx >= len(libros):
                print("Selección inválida.")
                continue

            print("1. Prestar\n2. Devolver\n3. Ver información")
            accion = input("Seleccione una acción: ")

            if accion == "1":
                libros[idx].prestar()
            elif accion == "2":
                libros[idx].devolver()
            elif accion == "3":
                libros[idx].mostrar_informacion()
            else:
                print("Acción no válida.")

        elif opcion == "3":
            print("Gracias por usar el sistema de biblioteca.")
            break
        else:
            print("Opción no válida.")