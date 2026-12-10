# Autor: Luis Ángel Basilio Ruiz
#Metodo burbuja - Bubble sort
numeros = [int (x) for x in input("Ingresa valores a la lista: ").split()]
for i in range (len(numeros)):
    for j in range(len(numeros) - 1):
        if numeros[j] > numeros[j + 1]:
            aux = numeros[j]
            numeros[j] = numeros[j + 1]
            numeros[j + 1] = aux

print("Lista ordenada: ", numeros)

"""
n = input("Ingresa numeros separados por espacio: ")
numeros = [int(x) for x in n.split()]
print("Lista original: ", numeros)
"""
