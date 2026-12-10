# Autor: Luis Ángel Basilio Ruiz
cola = []
print("La cola inicial es: ", cola)

#ENQUEUE
agregar = input("Ingresa la cantidad de datos que quieras: ")
cola.append(agregar)
print("Se agrego correctamente: ", cola)

print("La cola es: ", cola)

#DEQUEUE
eliminar = cola.pop(0)
print("Se elimino correctamente: ", eliminar)
print(cola)
eliminar1 = cola.pop(0)
print("Se ha eliminado correctamente: ", eliminar1)
print(cola)

if len(cola) == 0:
 print("La cola esta vacia")
else: 
 print("Tiene elementos")
