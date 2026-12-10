# Autor: Luis Ángel Basilio Ruiz
#EJEMPLO DEL PROFESOR SOBRE COLA ESTATICA 
"""
class colaestatica:
    def __init__ (self, capacidad):
     self.capacidad = capacidad
     self.cola = [None] * capacidad
     self.frente = 0
     self.final = 0
     self.tamano = 0

    def enqueue(self, elemento):
        if self.tamano == self.capacidad:
            print("Error, la cola esta llena")
            return False

        self.cola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self.tamano += 1
        return True

    def dequeue(self):
        if self.tamano == 0:
            print("La cola esta vacia, no puedes eliminar")
            return None

        elemento = self.cola[self.frente]
        self.cola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1
        return elemento

    def mostrar(self):
        if self.tamano == 0:
            print("La cola esta vacia")
            return
        elementos = []
        indice = self.frente
        for _ in range (self.tamano):
            elementos.append(self.cola[indice])
            indice = (indice + 1) % self.capacidad

        print("La cola ordenada es: ", elementos)

mi_cola = colaestatica(3)

mi_cola.enqueue("A")
mi_cola.enqueue("B")
mi_cola.enqueue("C")
mi_cola.mostrar()

print("El elemento eliminado es: ", mi_cola.dequeue())
mi_cola.mostrar()

mi_cola.enqueue("Z")
mi_cola.mostrar()

print("El elemento eliminado es: ", mi_cola.dequeue())
mi_cola.mostrar()
"""

#COLA ESTATICA CON MENU
class colaestatica:
    def __init__ (self, capacidad):
     self.capacidad = capacidad
     self.cola = [None] * capacidad
     self.frente = 0
     self.final = 0
     self.tamano = 0

    def enqueue(self, elemento):
        if self.tamano == self.capacidad:
            print("Error, la cola esta llena")
            return False

        self.cola[self.final] = elemento
        self.final = (self.final + 1) % self.capacidad
        self.tamano += 1
        return True

    def dequeue(self):
        if self.tamano == 0:
            print("La cola esta vacia, no puedes eliminar")
            return None

        elemento = self.cola[self.frente]
        self.cola[self.frente] = None
        self.frente = (self.frente + 1) % self.capacidad
        self.tamano -= 1
        return elemento

    def mostrar(self):
        if self.tamano == 0:
            print("La cola esta vacia")
            return
        elementos = []
        indice = self.frente
        for _ in range (self.tamano):
            elementos.append(self.cola[indice])
            indice = (indice + 1) % self.capacidad

        print("La cola ordenada es: ", elementos)

"--------------------------------------------------------"

capacidad= int(input("Ingresa la capacidad maxima de la cola: "))
mi_cola = colaestatica(capacidad)

while True:
    print("M E N U - P R I N C I P A L")
    print("1. Agregar")
    print("2. Eliminar")
    print("3. Mostrar")
    print("4. Salir")

    opcion = input("Ingresa una opcion del menu: ")

    if opcion == "1":

     for i in range(capacidad):
      agregar = input("Ingresa el elemento: ")
      mi_cola.enqueue(agregar)

    elif opcion == "2":
       print("El elemento eliminado es: ", mi_cola.dequeue)

    elif opcion == "3":
       print ("La cola es: ", mi_cola.mostrar())

    elif opcion == "4":
       print("Hasta luego")
       break

    else:
       print("ERROR, intenta de nuevo")