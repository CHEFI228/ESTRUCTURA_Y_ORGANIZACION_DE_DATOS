# Autor: Luis Ángel Basilio Ruiz
#Ordenamiento rapido
def quicksort(lista, inicio, fin):
    if inicio < fin:
        pivote = lista[fin]
        i = inicio - 1

        for j in range(inicio, fin):
            if lista[j] <= pivote:
             i += 1
             lista[i], lista[j] = lista[j], lista[i]

        lista[i + 1], lista[fin] = lista[fin], lista[i + 1]

        p = i + 1

        quicksort(lista, inicio, p - 1)
        quicksort(lista, p + 1, fin)

numeros = [int (x) for x in input("Ingresa valores a la lista: ").split()]

quicksort(numeros, 0, len(numeros) -1)
print("Lista ordenada: ", numeros)