# Autor: Luis Ángel Basilio Ruiz
class pila:
    def __init__(self):
        self.dato = [] 

    def push(self):
        numero = int(input("Ingresa un dato numerico: "))
        self.dato.append(numero)
        print("Haz ingresado correctamente")

    def pop(self):
        if len(self.dato) == 0:
            print("La pila esta vacia")
        else:
            numero = self.dato.pop()
            print("Numero eliminado: ", numero)

    def mostrar(self):
        print("La pila es: ", self.dato)

P = pila()

while True:
    print("MENU-PRINCIPAL")
    print("1. Insertar")
    print("2. Eliminar")
    print("3. Mostrar")
    print("4. Salir")

    opcion = input("Elige una opcion: ")

    if opcion == "1":
        P.push()

    elif opcion == "2":
        P.pop()

    elif opcion == "3":
        P.mostrar()

    elif opcion == "4":
        print("HASTA LUEGO FUTURO PROGRAMADOR")

    else:
        print("ERROR, ELIGE UNA OPCION DEL MENU")