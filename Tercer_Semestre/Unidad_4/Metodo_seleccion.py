# Autor: Luis Ángel Basilio Ruiz
#Metodo de seleccion - Selection Sort
numeros = [9, 7, 2, 1, 10, 5, 4, 3]
for i in range(len(numeros)):
    menor = i
    for j in range(i + 1, len(numeros)):
        if numeros[j] < numeros[menor]:
            menor = j

    aux = numeros[i]
    numeros[i] = numeros[menor]
    numeros[menor] = aux 
print("Lista ordenada: ", numeros)

"-------------------------------------------------------------"

numeros = ["MARTIN", "ROSARIO", "SUSANA", "YAEL", "FATIMA"]
for i in range(len(numeros)):
    menor = i
    for j in range(i + 1, len(numeros)):
        if numeros[j] < numeros[menor]:
            menor = j

    aux = numeros[i]
    numeros[i] = numeros[menor]
    numeros[menor] = aux 
print("Lista ordenada: ", numeros)