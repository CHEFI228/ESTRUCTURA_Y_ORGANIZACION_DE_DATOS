# Autor: Luis Ángel Basilio Ruiz
class coladinamica:
    def __init__ (self):
     self.cola = []

    def enqueue(self, elemento):
        self.cola.append(elemento)
        print("Se ha agregado correctamente: ", elemento)

    def dequeue(self):
       if len(self.cola) == 0:
          print("La cola esta vacia")
       else:
          eliminar = self.cola.pop(0)
          print("Se ha eliminado correctamente: ", eliminar)

    def front(self):
       if len(self.cola) == 0:
          print("La cola esta vacia")
       else:
          print("El elemento enfrent es: ", self.cola[0])

    def rear(self):
       if len(self.cola) == 0:
          print("La cola esta vacia")
       else: 
          print("El elemento final es: ", self.cola[-1])

    def mostrar(self):
       print(self.cola)

la_cola = coladinamica()

xy = input("Ingresa un valor separado por espacio: ")
yx = xy.split()

for chayo in yx:
   la_cola.enqueue(chayo)

la_cola.mostrar()

la_cola.dequeue()

la_cola.mostrar()

la_cola.front()

la_cola.rear()