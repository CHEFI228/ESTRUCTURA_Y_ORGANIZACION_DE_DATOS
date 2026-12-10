# Autor: Luis Ángel Basilio Ruiz
#self: sirve para que los metodos puedan acceder a los datos y funciones directamente

class pila:
    def __init__(self):
        self.elementos = [] 

    def push(self, dato):
        self.elementos.append(dato)

    def mostrar(self):
        print(self.elementos)

pl = pila()

pl.push(10)
pl.push(20)

pl.mostrar()