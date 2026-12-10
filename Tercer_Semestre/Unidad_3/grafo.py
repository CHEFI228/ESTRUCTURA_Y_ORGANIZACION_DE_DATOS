# Autor: Luis Ángel Basilio Ruiz
"""
grafo = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}
print(grafo)
"""

grafo = {}
def agregar_vertice(vertice):
    if vertice not in grafo:
        grafo[vertice] = []
def agregar_arista(origen, destino):
    agregar_vertice(origen)
    agregar_vertice(destino)
    grafo[origen].append(destino)
    grafo[destino].append(origen)
#Agregar conexiones
agregar_arista("A", "B")
agregar_arista("A", "C")
agregar_arista("B", "D")
agregar_arista("C", "D")
print(grafo)