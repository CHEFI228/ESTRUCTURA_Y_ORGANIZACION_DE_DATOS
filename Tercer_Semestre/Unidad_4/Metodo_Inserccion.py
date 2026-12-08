#Metodo de inserccion - Inserction sort
numeros = [2, 9, 6, 4, 8, 1]
for i in range(1, len(numeros)):
    actual = numeros[i]
    j = i - 1
    while j >= 0 and numeros[j] > actual:
        numeros[j + 1] = numeros[j]
        j -= 1

    numeros[j + 1] = actual
print("Lista ordenada: ", numeros)

"Luis Angel Basilio Ruiz"