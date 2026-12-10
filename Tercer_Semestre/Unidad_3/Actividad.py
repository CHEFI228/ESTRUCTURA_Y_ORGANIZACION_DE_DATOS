# Autor: Luis Ángel Basilio Ruiz
# ACTIVIDAD: MINIMO DE 10 NODOS DONDE INGRESE EL USUARIO LOS DATOS, DEBE IR EL PREORDEN, INORDEN Y POSTORDEN. 
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None

def preorden(nodo):
    if nodo:
        print(nodo.dato, end=" ")
        preorden(nodo.izquierda)
        preorden(nodo.derecha)

def inorden(nodo):
    if nodo:
        inorden(nodo.izquierda)
        print(nodo.dato, end=" ")
        inorden(nodo.derecha)

def postorden(nodo):
    if nodo:
        postorden(nodo.izquierda)
        postorden(nodo.derecha)
        print(nodo.dato, end=" ")

"-------------------------------------------------------"

while True:
    print("M E N U - P R I N C I P A L")
    print("1. Arbol")
    print("2. Salir")

    opcion = input("Selecciona una opcion del menu principal: ")

    if opcion == "1":
        while True:
            print("M E N U - A R B O L")
            print("1. Preorden")
            print("2. Inorden")
            print("3. Postorden")
            print("4. Salir del menu")

            opcion1 = input("Selecciona una opcion del menu de arbol: ")

            if opcion1 == "1":
               raiz = int(input("Ingresa el valor de la raiz: " ))
               raiz = Nodo(raiz)

               raiz.izquierda = int(input("Ingresa el valor del lado izquierdo: "))
               raiz.izquierda = Nodo(raiz.izquierda)

               raiz.derecha = int(input("Ingresa el valor del lado derecho: "))
               raiz.derecha = Nodo(raiz.derecha)

               raiz.izquierda.izquierda = int(input("Ingresa el valor del hijo izquierdo del nodo izquierdo: "))
               raiz.izquierda.izquierda = Nodo(raiz.izquierda.izquierda)

               raiz.derecha.derecha = int(input("Ingresa el valor del hijo derecho del nodo derecho: "))
               raiz.derecha.derecha = Nodo(raiz.derecha.derecha)

               raiz.izquierda.derecha = int(input("Ingresa el valor del hijo derecho del nodo izquierdo: "))
               raiz.izquierda.derecha = Nodo(raiz.izquierda.derecha)

               raiz.derecha.izquierda = int(input("Ingresa el valor del hijo izquierdo del nodo derecho: "))
               raiz.derecha.izquierda = Nodo(raiz.derecha.izquierda)

               raiz.izquierda.izquierda.izquierda = int(input("Ingresa el valor del hijo izquierdo del hijo izquierdo del nodo izquierdo: "))
               raiz.izquierda.izquierda.izquierda = Nodo(raiz.izquierda.izquierda.izquierda)

               raiz.derecha.derecha.derecha = int(input("Ingresa el valor del hijo derecho del hijo derecho del nodo derecho: "))
               raiz.derecha.derecha.derecha = Nodo(raiz.derecha.derecha.derecha)

               raiz.izquierda.derecha.izquierda = int(input("Ingresa el valor del hijo izquierdo del hijo derecho del nodo izquierdo: "))
               raiz.izquierda.derecha.izquierda = Nodo(raiz.izquierda.derecha.izquierda)

               print("El preorden es: ")
               preorden(raiz)
               print()

            elif opcion1 == "2":
                raiz = int(input("Ingresa el valor de la raiz: " ))
                raiz = Nodo(raiz)
                
                raiz.izquierda = int(input("Ingresa el valor del lado izquierdo: "))
                raiz.izquierda = Nodo(raiz.izquierda)
                
                raiz.derecha = int(input("Ingresa el valor del lado derecho: "))
                raiz.derecha = Nodo(raiz.derecha)
                
                raiz.izquierda.izquierda = int(input("Ingresa el valor del hijo izquierdo del nodo izquierdo: "))
                raiz.izquierda.izquierda = Nodo(raiz.izquierda.izquierda)
                
                raiz.derecha.derecha = int(input("Ingresa el valor del hijo derecho del nodo derecho: "))
                raiz.derecha.derecha = Nodo(raiz.derecha.derecha)
                
                raiz.izquierda.derecha = int(input("Ingresa el valor del hijo derecho del nodo izquierdo: "))
                raiz.izquierda.derecha = Nodo(raiz.izquierda.derecha)
                
                raiz.derecha.izquierda = int(input("Ingresa el valor del hijo izquierdo del nodo derecho: "))
                raiz.derecha.izquierda = Nodo(raiz.derecha.izquierda)
                
                raiz.izquierda.izquierda.izquierda = int(input("Ingresa el valor del hijo izquierdo del hijo izquierdo del nodo izquierdo: "))
                raiz.izquierda.izquierda.izquierda = Nodo(raiz.izquierda.izquierda.izquierda)
                
                raiz.derecha.derecha.derecha = int(input("Ingresa el valor del hijo derecho del hijo derecho del nodo derecho: "))
                raiz.derecha.derecha.derecha = Nodo(raiz.derecha.derecha.derecha)
                
                raiz.izquierda.derecha.izquierda = int(input("Ingresa el valor del hijo izquierdo del hijo derecho del nodo izquierdo: "))
                raiz.izquierda.derecha.izquierda = Nodo(raiz.izquierda.derecha.izquierda)
                
                print("El inorden es: ")
                inorden(raiz)
                print()

            elif opcion1 == "3":
                raiz = int(input("Ingresa el valor de la raiz: " ))
                raiz = Nodo(raiz)
                                
                raiz.izquierda = int(input("Ingresa el valor del lado izquierdo: "))
                raiz.izquierda = Nodo(raiz.izquierda)
                                
                raiz.derecha = int(input("Ingresa el valor del lado derecho: "))
                raiz.derecha = Nodo(raiz.derecha)
                                
                raiz.izquierda.izquierda = int(input("Ingresa el valor del hijo izquierdo del nodo izquierdo: "))
                raiz.izquierda.izquierda = Nodo(raiz.izquierda.izquierda)
                                
                raiz.derecha.derecha = int(input("Ingresa el valor del hijo derecho del nodo derecho: "))
                raiz.derecha.derecha = Nodo(raiz.derecha.derecha)
                                
                raiz.izquierda.derecha = int(input("Ingresa el valor del hijo derecho del nodo izquierdo: "))
                raiz.izquierda.derecha = Nodo(raiz.izquierda.derecha)
                                
                raiz.derecha.izquierda = int(input("Ingresa el valor del hijo izquierdo del nodo derecho: "))
                raiz.derecha.izquierda = Nodo(raiz.derecha.izquierda)
                                
                raiz.izquierda.izquierda.izquierda = int(input("Ingresa el valor del hijo izquierdo del hijo izquierdo del nodo izquierdo: "))
                raiz.izquierda.izquierda.izquierda = Nodo(raiz.izquierda.izquierda.izquierda)
                                
                raiz.derecha.derecha.derecha = int(input("Ingresa el valor del hijo derecho del hijo derecho del nodo derecho: "))
                raiz.derecha.derecha.derecha = Nodo(raiz.derecha.derecha.derecha)
                                
                raiz.izquierda.derecha.izquierda = int(input("Ingresa el valor del hijo izquierdo del hijo derecho del nodo izquierdo: "))
                raiz.izquierda.derecha.izquierda = Nodo(raiz.izquierda.derecha.izquierda)
                                
                print("El postorden es: ")
                postorden(raiz)
                print()

            elif opcion1 == "4":
                print("=======================")
                print("Saliendo del menu arbol")
                print("=======================")
                break

            else:
                print("===========================")
                print("Elige una opcion del 1 al 4")
                print("===========================")

    elif opcion == "2":
        print("===========================")
        print("HASTA LUEGO, FUTURO IRON MAN")
        print("===========================")
        break

    else:
        print("===========================")
        print("Elige una opcion del 1 al 2")
        print("===========================")