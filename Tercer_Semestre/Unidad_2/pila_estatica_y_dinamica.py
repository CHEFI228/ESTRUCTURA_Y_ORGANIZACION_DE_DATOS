# Autor: Luis Ángel Basilio Ruiz
#Pila estatica
capacidad_maxima = 3
pila = []

#isempty
if len(pila) == 0:
    print("Tu pila esta vacia")

#push
elementos_agregados = [2, 3, 4]
for elemento in elementos_agregados:
    #isfull
    if len(pila) == capacidad_maxima:
        print("No puedes agregar nada")
    else:
        pila.append(elemento)
        print("Se inserto el valor")
print(pila)

#Verificar el estado de la pila
if len(pila) == capacidad_maxima:
    print("La pila alcanzo su capacidad maxima")

#peek/top
if len(pila) > 0:
    cima = pila[-1]
    print("El elemento de la cima es: ", cima)

#pop
if len(pila) == 0:
    print("No puedes eliminar nada, la pila esta vacia")
else:
    elementos_eliminados = pila.pop()
    print("El elemento eliminado es: ", elementos_eliminados)
print(pila)

