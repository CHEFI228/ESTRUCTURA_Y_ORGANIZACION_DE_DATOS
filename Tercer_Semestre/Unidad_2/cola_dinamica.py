# Autor: Luis Ángel Basilio Ruiz
cola = []
print("La cola inicial es: ", cola)

#ENQUEUE
cola.append("A")
print("Se agrego correctamente: ", cola)
cola.append("B")
print("Se agrego correctamente: ", cola)
cola.append("C")
print("Se agrego correctamente: ", cola)
cola.append("D")
print("Se agrego correctamente: ", cola)
cola.append("E")
print("Se agrego correctamente: ", cola)
cola.append("F")
print("Se agrego correctamente: ", cola)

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
