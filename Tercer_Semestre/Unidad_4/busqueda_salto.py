# Autor: Luis Ángel Basilio Ruiz
#BUSQUEDA POR SALTOS
import math
numeros = [1, 3, 5, 7, 9, 15, 30, 40, 50]
buscar = int(input("Ingresa el numero a buscar: "))

n = len(numeros)
salto = int(math.sqrt(n))

inicio = 0
fin = salto

while inicio < n and numeros[min(fin, n) - 1] < buscar:
    inicio = fin
    fin += salto

    if inicio >= n:
        break
for i in range(inicio, min(fin, n)):
    if numeros[i] == buscar:
        print("Numero encontrado en la posicion:", i)
        break
else:
    print("Numero no econtrado")