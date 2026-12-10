# Autor: Luis Ángel Basilio Ruiz
#BUSQUEDA EXPONENCIAL
numeros = [2, 4, 6, 8, 10, 12, 14, 65, 68]
buscar = int(input("Ingresa el numero a buscar: "))

n = len(numeros)
indice = -1

if n > 0 and numeros[0] == buscar:
    indice = 0 
else:
    i = 1
    while i < n and numeros[i] <= buscar:
        i = i * 2
    inicio = i // 2
    fin = min(i, n - 1)

    while inicio <= fin:
        medio = (inicio + fin) // 2
        if numeros[medio] == buscar:
            indice = medio
            break
        elif numeros[medio] < buscar:
            inicio =  medio + 1
        else:
            fin = medio - 1
if indice != -1:
    print("Numero encontrado en el indice: ", indice)
else:
    print("Numero no encontrado")