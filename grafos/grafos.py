import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

# 1. RED DE DISTRIBUCIÓN
nombre_nodos = [
    'Bodega Central',
    'Sucursal Norte',
    'Sucursal Sur',
    'Zona Este',
    'Zona Oeste'
]

# Matriz de adyacencia (Grafo no dirigido)
matriz_adyacencia = np.array([
    [0, 1, 1, 1, 0],  # Bodega central
    [1, 0, 1, 0, 1],  # Sucursal Norte
    [1, 1, 0, 1, 1],  # Sucursal Sur
    [1, 0, 1, 0, 0],  # Zona Este
    [0, 1, 1, 0, 0]   # Zona Oeste
])

# 2. Validación de Camino / Circuito de Euler
def validar_euler(matriz):
    grados = np.sum(matriz, axis=1)
    impares = sum(1 for g in grados if g % 2 != 0)
    if impares == 0:
        return 'Circuito de EULER encontrado: Se pueden recorrer todas las ARISTAS pasando una sola vez por cada una y regresando al punto de partida.'
    elif impares == 2:
        return 'Camino de Euler encontrado: Se pueden recorrer todas las ARISTAS pasando una sola vez por cada una, con puntos de inicio y fin distintos.'
    else:
        return 'No cumple con las condiciones para Euler (tiene más de dos nodos con grado impar).'

# 3. Validación de Camino y Ciclo Hamiltoniano
def buscar_camino_hamiltoniano(matriz):
    n = len(matriz)
    def backtrack(actual, camino):
        if len(camino) == n:
            return camino
        for vecino in range(n):
            if matriz[actual][vecino] == 1 and vecino not in camino:
                res = backtrack(vecino, camino + [vecino])
                if res:
                    return res
        return None

    for start in range(n):
        camino_encontrado = backtrack(start, [start])
        if camino_encontrado:
            # Verificar si también es un circuito (cierra el ciclo al inicio)
            es_ciclo = matriz[camino_encontrado[-1]][camino_encontrado[0]] == 1
            return camino_encontrado, es_ciclo
    return None, False

# Ejecución de validaciones en consola
print('--- ANÁLISIS DE RUTAS DE LOGÍSTICA ---')
print(f'1. Validación euleriana: {validar_euler(matriz_adyacencia)}')

hamilton, es_ciclo = buscar_camino_hamiltoniano(matriz_adyacencia)
if hamilton:
    nombres_camino = [nombre_nodos[i] for i in hamilton]
    tipo_ruta = "Ciclo Hamiltoniano (Cerrado)" if es_ciclo else "Camino Hamiltoniano (Abierto)"
    print(f'2. {tipo_ruta}:')
    print(f"   Ruta: {' --> '.join(nombres_camino)}")
    if es_ciclo:
        print(f"   Regresa al punto de origen: {nombres_camino[0]}")
else:
    print('2. No se encontró un camino Hamiltoniano válido.')

# 4. Gráfico del Grafo optimizado con NetworkX y Matplotlib
G = nx.from_numpy_array(matriz_adyacencia)
mapping = {i: nombre_nodos[i] for i in range(len(nombre_nodos))}
G = nx.relabel_nodes(G, mapping)

plt.figure(figsize=(9, 7))

# Layout con mayor separación para evitar solapamiento de textos largos
pos = nx.spring_layout(G, seed=42, k=1.2) 

# Dibujar nodos con un diseño más profesional
nx.draw_networkx_nodes(
    G, pos, 
    node_color='#1c6e49', 
    node_size=3800, 
    edgecolors='black', 
    linewidths=1.5
)

# Dibujar aristas
nx.draw_networkx_edges(
    G, pos, 
    edge_color='#7f8c8d', 
    width=2.5, 
    alpha=0.7
)

# Dibujar etiquetas de texto dentro de los nodos
nx.draw_networkx_labels(
    G, pos, 
    font_color='white', 
    font_size=9, 
    font_weight='bold'
)

plt.title(
    'Mapa de Conectividad - Red de Envíos y Logística',
    fontsize=13,
    fontweight='bold',
    pad=15
)
plt.axis('off')
plt.tight_layout()
plt.show()