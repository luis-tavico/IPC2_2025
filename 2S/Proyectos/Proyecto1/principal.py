from lector_xml import cargar_archivo_xml
from procesador import construir_matrices, imprimir_matriz, agrupar_estaciones, generar_matrices_reducidas
import pandas as pd

ruta = "archivo_entrada.xml"
campos = cargar_archivo_xml(ruta)

# Procesar el primer campo del archivo
if campos:
    campo = campos[0]

    print(f"Procesando el campo: {campo.nombre}")

    # Construir matrices originales
    matriz_suelo, matriz_cultivo = construir_matrices(campo)

    # imprimir matrices
    print("----------DATOS INICIALES----------")
    imprimir_matriz("Frecuencias de Suelo:", matriz_suelo)
    imprimir_matriz("Frecuencias de Cultivo", matriz_cultivo)

    # Agrupar estaciones por patrones
    grupos = agrupar_estaciones(matriz_suelo, matriz_cultivo)

    # Generar matrices reducidas
    nombres, red_suelo, red_cultivo = generar_matrices_reducidas(grupos, matriz_suelo, matriz_cultivo)

    # Mostrar resultados
    print("----------DATOS FINALES----------")
    print("\nEstaciones Reducidas:")
    for id_nuevo, nombre_original in nombres.items():
        print(f"{id_nuevo} → {nombre_original}")

    imprimir_matriz("Frecuencias de Suelo:", red_suelo)
    imprimir_matriz("Frecuencias de Cultivo", red_cultivo)

else:
    print("No se encontraron campos en el XML.")
