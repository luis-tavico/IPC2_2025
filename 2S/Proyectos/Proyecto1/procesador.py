from collections import defaultdict
import pandas as pd

def construir_matrices(campo):
    estaciones = [e.id for e in campo.estaciones]
    sensores_suelo = [s.id for s in campo.sensores_suelo]
    sensores_cultivo = [s.id for s in campo.sensores_cultivo]

    # Inicializar matrices
    matriz_suelo = {e: {s: 0 for s in sensores_suelo} for e in estaciones}
    matriz_cultivo = {e: {s: 0 for s in sensores_cultivo} for e in estaciones}

    # Llenar matriz de suelo
    for sensor in campo.sensores_suelo:
        for id_estacion, frecuencia in sensor.frecuencias.items():
            matriz_suelo[id_estacion][sensor.id] = frecuencia

    # Llenar matriz de cultivo
    for sensor in campo.sensores_cultivo:
        for id_estacion, frecuencia in sensor.frecuencias.items():
            matriz_cultivo[id_estacion][sensor.id] = frecuencia

    return matriz_suelo, matriz_cultivo

def convertir_a_patron(matriz):
    patrones = {}
    for estacion, sensores in matriz.items():
        patron = tuple(1 if val > 0 else 0 for val in sensores.values())
        patrones[estacion] = patron
    return patrones

def agrupar_estaciones(matriz_suelo, matriz_cultivo):
    patron_suelo = convertir_a_patron(matriz_suelo)
    patron_cultivo = convertir_a_patron(matriz_cultivo)

    # Unificar por patron conjunto
    grupos = defaultdict(list)
    for estacion in matriz_suelo.keys():
        clave = (patron_suelo[estacion], patron_cultivo[estacion])
        grupos[clave].append(estacion)

    return grupos

def generar_matrices_reducidas(grupos, matriz_suelo, matriz_cultivo):
    matriz_reducida_suelo = {}
    matriz_reducida_cultivo = {}
    nombre_estaciones = {}

    i = 1
    for estaciones in grupos.values():
        id_reducido = f"e{i:02}"
        nombre_estaciones[id_reducido] = ", ".join(estaciones)

        # Inicializar frecuencias
        suelo_sumado = defaultdict(int)
        cultivo_sumado = defaultdict(int)

        for est in estaciones:
            for sensor_id, freq in matriz_suelo[est].items():
                suelo_sumado[sensor_id] += freq
            for sensor_id, freq in matriz_cultivo[est].items():
                cultivo_sumado[sensor_id] += freq

        matriz_reducida_suelo[id_reducido] = dict(suelo_sumado)
        matriz_reducida_cultivo[id_reducido] = dict(cultivo_sumado)

        i += 1

    return nombre_estaciones, matriz_reducida_suelo, matriz_reducida_cultivo

def imprimir_matriz(nombre, matriz):
    print(f"\n{nombre}")
    df = pd.DataFrame(matriz).T
    print(df.to_string())